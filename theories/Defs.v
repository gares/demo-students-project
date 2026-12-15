(** * Definitions used by the exercises *)

(** [double n] is [n] times two. *)
Fixpoint double (n : nat) : nat :=
  match n with
  | 0 => 0
  | S n => S (S (double n))
  end.

Lemma double_plus (n : nat) : double n = n + n.
Proof.
  induction n as [|n IH]; simpl.
  - reflexivity.
  - rewrite IH, <- plus_n_Sm. reflexivity.
Qed.

(** [slow n] takes about [2^n] steps to compute [true]. *)
Fixpoint slow (n : nat) : bool :=
  match n with
  | 0 => true
  | S m => andb (slow m) (slow m)
  end.
