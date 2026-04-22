import time
import numpy as np
import string


class GraphDecryptor:
    def __init__(self):
        # must match the chars used in GraphEncryptor
        chars = string.ascii_lowercase + " "
        self.reverse_lookup = {i + 1: char for i, char in enumerate(chars)}

    def indices_to_text(self, indices):
        return ''.join([self.reverse_lookup.get(int(round(idx)), '?') for idx in indices])

    def decrypt(self, cipher_matrix, special_char_index, key_used):
        start_time = time.perf_counter()

        try:
            key_inv = np.linalg.inv(key_used)
        except np.linalg.LinAlgError:
            end_time = time.perf_counter()
            return "DECRYPTION FAILED (singular key)", end_time - start_time

        recovered_matrix = np.dot(key_inv, cipher_matrix)
        recovered_matrix = np.round(recovered_matrix).astype(int)

        n = recovered_matrix.shape[0] - 1
        recovered_indices = []
        current_char = special_char_index

        for i in range(1, n + 1):
            if i == 1:
                weight = recovered_matrix[0, 1]
                next_char = special_char_index + weight
            else:
                weight = recovered_matrix[i - 1, i]
                next_char = current_char + weight

            recovered_indices.append(next_char)
            current_char = next_char

        recovered_text = self.indices_to_text(recovered_indices)

        end_time = time.perf_counter()
        dec_time = end_time - start_time

        return recovered_text, dec_time
