from logic import *

AKnight = Symbol("A is a Knight")
AKnave = Symbol("A is a Knave")

BKnight = Symbol("B is a Knight")
BKnave = Symbol("B is a Knave")

CKnight = Symbol("C is a Knight")
CKnave = Symbol("C is a Knave")


knowledge0 = And(
    Or(AKnight, AKnave),
    Not(And(AKnight, AKnave)),
    Biconditional(AKnight, And(AKnight, AKnave)),
    Biconditional(AKnave, Not(And(AKnight, AKnave)))
)



knowledge1 = And(
    Or(AKnight, AKnave),
    Not(And(AKnight, AKnave)),

    Or(BKnight, BKnave),
    Not(And(BKnight, BKnave)),

    Biconditional(AKnight, And(AKnave, BKnave))
)

knowledge3 = And(
    # A is either a knight or a knave
    Or(AKnight, AKnave),
    Not(And(AKnight, AKnave)),

    # B is either a knight or a knave
    Or(BKnight, BKnave),
    Not(And(BKnight, BKnave)),

    # C is either a knight or a knave
    Or(CKnight, CKnave),
    Not(And(CKnight, CKnave)),

    # A says either "I am a knight" or "I am a knave"
    Or(
        And(AKnight, AKnight),
        And(AKnave, AKnave)
    ),

    # B claims A said "I am a knave"
    Biconditional(BKnight, And(AKnight, AKnave)),

    # B says C is a knave
    Biconditional(BKnight, CKnave),

    # C says A is a knight
    Biconditional(CKnight, AKnight)
)




knowledge2 = And(
    Or(AKnight, AKnave),
    Not(And(AKnight, AKnave)),

    Or(BKnight, BKnave),
    Not(And(BKnight, BKnave)),

    Biconditional(AKnight, Or(
        And(AKnight, BKnight),
        And(AKnave, BKnave)
    )),

    Biconditional(BKnight, Or(
        And(AKnight, BKnave),
        And(AKnave, BKnight)
    ))
)



def main():
    symbols = [AKnight, AKnave, BKnight, BKnave, CKnight, CKnave]
    puzzles = [
        ("Puzzle 0", knowledge0),
        ("Puzzle 1", knowledge1),
        ("Puzzle 2", knowledge2),
        ("Puzzle 3", knowledge3)
    ]
    for puzzle, knowledge in puzzles:
        print(puzzle)
        if len(knowledge.conjuncts) == 0:
            print("    Not yet implemented.")
        else:
            for symbol in symbols:
                if model_check(knowledge, symbol):
                    print(f"    {symbol}")


if __name__ == "__main__":
    main()
