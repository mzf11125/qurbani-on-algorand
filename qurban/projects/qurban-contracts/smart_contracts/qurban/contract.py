from algopy import ARC4Contract, Global, String, UInt64 

# --- Qurban Tokenization Smart Contract ---
#
# This is a simple smart contract to manage a Qurban program
# by "tokenizing" animals. It keeps a global count of all
# animals registered in the contract's state.
#
class QurbanTokenization(ARC4Contract):
    """
    A simple ARC4 contract for tokenizing Qurban animals.
    """

    # --- Global State ---
    # We define a variable to store the total number of animals
    # tokenized. This is stored in the contract's global state.
    total_animals: Global[UInt64]

    @create
    def create(self) -> None:
        """
        This method is called only once, when the contract is deployed.
        We use it to initialize our global state variable to zero.
        """
        self.total_animals = UInt64(0)

    @abimethod
    def tokenize_animal(self, animal_type: String) -> UInt64:
        """
        A method to register or "tokenize" a new animal for Qurban.

        It takes the type of animal (like "Goat" or "Cow") as input,
        increments the total count, and returns the new total.

        Args:
            animal_type (String): The type of animal being tokenized (e.g., "Goat", "Cow").
                                  In this simple example, we don't use this argument,
                                  but it shows how you can accept input.

        Returns:
            UInt64: The new total number of tokenized animals.
        """
        # Increment the global counter
        self.total_animals = self.total_animals + UInt64(1)

        # You could add more logic here, like logging the animal_type
        # For now, we just return the new total.
        return self.total_animals

    @abimethod(allow_actions=["NoOp"])
    def get_total_animals(self) -> UInt64:
        """
        A read-only method to check the total number of animals tokenized.

        Returns:
            UInt64: The current total count stored in global state.
        """
        return self.total_animals
