(** * Exercises

    Before working on this file, run "Rocq: Compile the project
    (WebAssembly)" from the command palette (Ctrl+Shift+P): it compiles
    [Defs.v], which is needed by the next line. Run it again after changing
    [Defs.v]. *)

From Course Require Import Defs.

(** Exercise 1. Hint: [double_plus]. *)
Lemma double_even (n : nat) : exists k, double n = k + k.
Proof.
Admitted.

(** Exercise 2. Hint: induction on [n]. *)
Lemma double_add (n m : nat) : double (n + m) = double n + double m.
Proof.
Admitted.

(** Exercise 3. *)
Lemma double_injective (n m : nat) : double n = double m -> n = m.
Proof.
Admitted.

(** A long computation (hours). Remove the comment around it: Rocq starts
    computing. Then edit a line above it: Rocq stops.

Eval lazy in slow 30.
*)
