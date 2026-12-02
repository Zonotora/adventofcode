let rec read_numbers () =
  match read_line () with
  | line -> int_of_string line :: read_numbers ()
  | exception End_of_file -> []

let numbers = read_numbers()

type ratio = {value: int; count: int};;

let d : (int, int) Hashtbl.t = Hashtbl.create 16

let add_number_to_common k =   
    match Hashtbl.find_opt d k with
  | Some value -> Hashtbl.replace d k (value + 1)
  | None -> Hashtbl.replace d k 1

let () =
  List.iter (add_number_to_common) numbers

let sorted tbl =
  Hashtbl.to_seq tbl
  |> List.of_seq
  |> List.sort (fun (_, v1) (_, v2) -> compare v1 v2)

let ans1 =
  List.rev (sorted d)
  |> List.take 3
  |> List.map fst 
  |> List.fold_left ( * ) 1
let ans2 =
  List.take 3 (sorted d)
  |> List.map fst 
  |> List.fold_left ( * ) 1

let () =
  Printf.printf "%d\n" ans1;
  Printf.printf "%d\n" ans2
