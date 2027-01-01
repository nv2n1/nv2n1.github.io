---
title: "MoreLabels.Hashtbl(3)"
name: "morelabels-hashtbl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-morelabels-hashtbl/"
description: "MoreLabels.Hashtbl – no description"
---

<p>MoreLabels.Hashtbl – no description</p> <h2>Module</h2>
<p>Module MoreLabels.Hashtbl</p> <h2>Documentation</h2>
<p>Module <b>Hashtbl</b> <br/> : <b>sig end</b></p>

<p>Hash tables and hash functions.</p>
<p>Hash tables are hashed association tables, with in-place modification. Because most operations on a hash table modify their input, they're more commonly used in imperative code. The lookup of the value associated with a key (see <b>MoreLabels.Hashtbl.find</b> , <b>MoreLabels.Hashtbl.find_opt</b> ) is normally very fast, often faster than the equivalent lookup in <b>MoreLabels.Map</b> .</p>
<p>The functors <b>MoreLabels.Hashtbl.Make</b> and <b>MoreLabels.Hashtbl.MakeSeeded</b> can be used when performance or flexibility are key. The user provides custom equality and hash functions for the key type, and obtains a custom hash table type for this particular type of key.</p>
<p>Warning a hash table is only as good as the hash function. A bad hash function will turn the table into a degenerate association list, with linear time lookup instead of constant time lookup.</p>
<p>The polymorphic <b>MoreLabels.Hashtbl.t</b> hash table is useful in simpler cases or in interactive environments. It uses the polymorphic <b>MoreLabels.Hashtbl.hash</b> function defined in the OCaml runtime (at the time of writing, it's SipHash), as well as the polymorphic equality <b>(=)</b> .</p>
<p>See <b>MoreLabels.Hashtbl.examples</b> .</p>
<p>Unsynchronized accesses</p>
<p>Unsynchronized accesses to a hash table may lead to an invalid hash table state. Thus, concurrent accesses to a hash tables must be synchronized (for instance with a <b>Mutex.t</b> ).</p> <h3>Generic interface</h3>
<p><i>type</i> <b>('a, 'b)</b> <i>t</i> = <b>('a, 'b) Hashtbl.t</b></p>

<p>The type of hash tables from type <b>'a</b> to type <b>'b</b> .</p>

<p><i>val create</i> : <b>?random:bool -&gt; int -&gt; ('a, 'b) t</b></p>

<p><b>Hashtbl.create n</b> creates a new, empty hash table, with initial size greater or equal to the suggested size <b>n</b> . For best results, <b>n</b> should be on the order of the expected number of elements that will be in the table. The table grows as needed, so <b>n</b> is just an initial guess. If <b>n</b> is very small or negative then it is disregarded and a small default size is used.</p>
<p>The optional <b>~random</b> parameter (a boolean) controls whether the internal organization of the hash table is randomized at each execution of <b>Hashtbl.create</b> or deterministic over all executions.</p>
<p>A hash table that is created with <b>~random</b> set to <b>false</b> uses a fixed hash function ( <b>MoreLabels.Hashtbl.hash</b> ) to distribute keys among buckets. As a consequence, collisions between keys happen deterministically. In Web-facing applications or other security-sensitive applications, the deterministic collision patterns can be exploited by a malicious user to create a denial-of-service attack: the attacker sends input crafted to create many collisions in the table, slowing the application down.</p>
<p>A hash table that is created with <b>~random</b> set to <b>true</b> uses the seeded hash function <b>MoreLabels.Hashtbl.seeded_hash</b> with a seed that is randomly chosen at hash table creation time. In effect, the hash function used is randomly selected among <b>2^{30}</b> different hash functions. All these hash functions have different collision patterns, rendering ineffective the denial-of-service attack described above. However, because of randomization, enumerating all elements of the hash table using <b>MoreLabels.Hashtbl.fold</b> or <b>MoreLabels.Hashtbl.iter</b> is no longer deterministic: elements are enumerated in different orders at different runs of the program.</p>
<p>If no <b>~random</b> parameter is given, hash tables are created in non-random mode by default. This default can be changed either programmatically by calling <b>MoreLabels.Hashtbl.randomize</b> or by setting the <b>R</b> flag in the <b>OCAMLRUNPARAM</b> environment variable.</p>

<p><b>Before4.00</b> the <b>~random</b> parameter was not present and all hash tables were created in non-randomized mode.</p>

<p><i>val clear</i> : <b>('a, 'b) t -&gt; unit</b></p>
<p>Empty a hash table. Use <b>reset</b> instead of <b>clear</b> to shrink the size of the bucket table to its initial size.</p>

<p><i>val reset</i> : <b>('a, 'b) t -&gt; unit</b></p>
<p>Empty a hash table and shrink the size of the bucket table to its initial size.</p>

<p><b>Since</b> 4.00</p>

<p><i>val copy</i> : <b>('a, 'b) t -&gt; ('a, 'b) t</b></p>
<p>Return a copy of the given hashtable.</p>

<p><i>val add</i> : <b>('a, 'b) t -&gt; key:'a -&gt; data:'b -&gt; unit</b></p>

<p><b>Hashtbl.add tbl ~key ~data</b> adds a binding of <b>key</b> to <b>data</b> in table <b>tbl</b> .</p>
<p>Warning: Previous bindings for <b>key</b> are not removed, but simply hidden. That is, after performing <b>MoreLabels.Hashtbl.remove</b> <b>tbl key</b> , the previous binding for <b>key</b> , if any, is restored. (Same behavior as with association lists.)</p>
<p>If you desire the classic behavior of replacing elements, see <b>MoreLabels.Hashtbl.replace</b> .</p>

<p><i>val find</i> : <b>('a, 'b) t -&gt; 'a -&gt; 'b</b></p>

<p><b>Hashtbl.find tbl x</b> returns the current binding of <b>x</b> in <b>tbl</b> , or raises <b>Not_found</b> if no such binding exists.</p>

<p><i>val find_opt</i> : <b>('a, 'b) t -&gt; 'a -&gt; 'b option</b></p>

<p><b>Hashtbl.find_opt tbl x</b> returns the current binding of <b>x</b> in <b>tbl</b> , or <b>None</b> if no such binding exists.</p>

<p><b>Since</b> 4.05</p>

<p><i>val find_all</i> : <b>('a, 'b) t -&gt; 'a -&gt; 'b list</b></p>

<p><b>Hashtbl.find_all tbl x</b> returns the list of all data associated with <b>x</b> in <b>tbl</b> . The current binding is returned first, then the previous bindings, in reverse order of introduction in the table.</p>

<p><i>val mem</i> : <b>('a, 'b) t -&gt; 'a -&gt; bool</b></p>

<p><b>Hashtbl.mem tbl x</b> checks if <b>x</b> is bound in <b>tbl</b> .</p>

<p><i>val remove</i> : <b>('a, 'b) t -&gt; 'a -&gt; unit</b></p>

<p><b>Hashtbl.remove tbl x</b> removes the current binding of <b>x</b> in <b>tbl</b> , restoring the previous binding if it exists. It does nothing if <b>x</b> is not bound in <b>tbl</b> .</p>

<p><i>val replace</i> : <b>('a, 'b) t -&gt; key:'a -&gt; data:'b -&gt; unit</b></p>

<p><b>Hashtbl.replace tbl ~key ~data</b> replaces the current binding of <b>key</b> in <b>tbl</b> by a binding of <b>key</b> to <b>data</b> . If <b>key</b> is unbound in <b>tbl</b> , a binding of <b>key</b> to <b>data</b> is added to <b>tbl</b> . This is functionally equivalent to <b>MoreLabels.Hashtbl.remove</b> <b>tbl key</b> followed by <b>MoreLabels.Hashtbl.add</b> <b>tbl key data</b> .</p>

<p><i>val iter</i> : <b>f:(key:'a -&gt; data:'b -&gt; unit) -&gt; ('a, 'b) t -&gt; unit</b></p>

<p><b>Hashtbl.iter ~f tbl</b> applies <b>f</b> to all bindings in table <b>tbl</b> . <b>f</b> receives the key as first argument, and the associated value as second argument. Each binding is presented exactly once to <b>f</b> .</p>
<p>The order in which the bindings are passed to <b>f</b> is unspecified. However, if the table contains several bindings for the same key, they are passed to <b>f</b> in reverse order of introduction, that is, the most recent binding is passed first.</p>
<p>If the hash table was created in non-randomized mode, the order in which the bindings are enumerated is reproducible between successive runs of the program, and even between minor versions of OCaml. For randomized hash tables, the order of enumeration is entirely random.</p>
<p>The behavior is not specified if the hash table is modified by <b>f</b> during the iteration.</p>

<p><i>val filter_map_inplace</i> : <b>f:(key:'a -&gt; data:'b -&gt; 'b option) -&gt; ('a, 'b) t -&gt; unit</b></p>

<p><b>Hashtbl.filter_map_inplace ~f tbl</b> applies <b>f</b> to all bindings in table <b>tbl</b> and update each binding depending on the result of <b>f</b> . If <b>f</b> returns <b>None</b> , the binding is discarded. If it returns <b>Some new_val</b> , the binding is update to associate the key to <b>new_val</b> .</p>
<p>Other comments for <b>MoreLabels.Hashtbl.iter</b> apply as well.</p>

<p><b>Since</b> 4.03</p>

<p><i>val fold</i> : <b>f:(key:'a -&gt; data:'b -&gt; 'acc -&gt; 'acc) -&gt;</b> <b>('a, 'b) t -&gt; init:'acc -&gt; 'acc</b></p>

<p><b>Hashtbl.fold ~f tbl ~init</b> computes <b>(f kN dN ... (f k1 d1 init)...)</b> , where <b>k1 ... kN</b> are the keys of all bindings in <b>tbl</b> , and <b>d1 ... dN</b> are the associated values. Each binding is presented exactly once to <b>f</b> .</p>
<p>The order in which the bindings are passed to <b>f</b> is unspecified. However, if the table contains several bindings for the same key, they are passed to <b>f</b> in reverse order of introduction, that is, the most recent binding is passed first.</p>
<p>If the hash table was created in non-randomized mode, the order in which the bindings are enumerated is reproducible between successive runs of the program, and even between minor versions of OCaml. For randomized hash tables, the order of enumeration is entirely random.</p>
<p>The behavior is not specified if the hash table is modified by <b>f</b> during the iteration.</p>

<p><i>val length</i> : <b>('a, 'b) t -&gt; int</b></p>

<p><b>Hashtbl.length tbl</b> returns the number of bindings in <b>tbl</b> . It takes constant time. Multiple bindings are counted once each, so <b>Hashtbl.length</b> gives the number of times <b>Hashtbl.iter</b> calls its first argument.</p>

<p><i>val randomize</i> : <b>unit -&gt; unit</b></p>
<p>After a call to <b>Hashtbl.randomize()</b> , hash tables are created in randomized mode by default: <b>MoreLabels.Hashtbl.create</b> returns randomized hash tables, unless the <b>~random:false</b> optional parameter is given. The same effect can be achieved by setting the <b>R</b> parameter in the <b>OCAMLRUNPARAM</b> environment variable.</p>
<p>It is recommended that applications or Web frameworks that need to protect themselves against the denial-of-service attack described in <b>MoreLabels.Hashtbl.create</b> call <b>Hashtbl.randomize()</b> at initialization time before any domains are created.</p>
<p>Note that once <b>Hashtbl.randomize()</b> was called, there is no way to revert to the non-randomized default behavior of <b>MoreLabels.Hashtbl.create</b> . This is intentional. Non-randomized hash tables can still be created using <b>Hashtbl.create ~random:false</b> .</p>

<p><b>Since</b> 4.00</p>

<p><i>val is_randomized</i> : <b>unit -&gt; bool</b></p>
<p>Return <b>true</b> if the tables are currently created in randomized mode by default, <b>false</b> otherwise.</p>

<p><b>Since</b> 4.03</p>

<p><i>val rebuild</i> : <b>?random:bool -&gt;</b> <b>('a, 'b) t -&gt; ('a, 'b) t</b></p>
<p>Return a copy of the given hashtable. Unlike <b>MoreLabels.Hashtbl.copy</b> , <b>MoreLabels.Hashtbl.rebuild</b> <b>h</b> re-hashes all the (key, value) entries of the original table <b>h</b> . The returned hash table is randomized if <b>h</b> was randomized, or the optional <b>random</b> parameter is true, or if the default is to create randomized hash tables; see <b>MoreLabels.Hashtbl.create</b> for more information.</p>

<p><b>MoreLabels.Hashtbl.rebuild</b> can safely be used to import a hash table built by an old version of the <b>MoreLabels.Hashtbl</b> module, then marshaled to persistent storage. After unmarshaling, apply <b>MoreLabels.Hashtbl.rebuild</b> to produce a hash table for the current version of the <b>MoreLabels.Hashtbl</b> module.</p>

<p><b>Since</b> 4.12</p>

<p><i>type statistics</i> = <b>Hashtbl.statistics</b> = { <br/> num_bindings : <b>int</b> ; (* Number of bindings present in the table. Same value as returned by <b>MoreLabels.Hashtbl.length</b> . <br/> *) <br/> num_buckets : <b>int</b> ; (* Number of buckets in the table. <br/> *) <br/> max_bucket_length : <b>int</b> ; (* Maximal number of bindings per bucket. <br/> *) <br/> bucket_histogram : <b>int array</b> ; (* Histogram of bucket sizes. This array <b>histo</b> has length <b>max_bucket_length + 1</b> . The value of <b>histo.(i)</b> is the number of buckets whose size is <b>i</b> . <br/> *) <br/> }</p>

<p><b>Since</b> 4.00</p>

<p><i>val stats</i> : <b>('a, 'b) t -&gt; statistics</b></p>

<p><b>Hashtbl.stats tbl</b> returns statistics about the table <b>tbl</b> : number of buckets, size of the biggest bucket, distribution of buckets by size.</p>

<p><b>Since</b> 4.00</p>

 <h3>Hash tables and Sequences</h3>
<p><i>val to_seq</i> : <b>('a, 'b) t -&gt; ('a * 'b) Seq.t</b></p>
<p>Iterate on the whole table. The order in which the bindings appear in the sequence is unspecified. However, if the table contains several bindings for the same key, they appear in reversed order of introduction, that is, the most recent binding appears first.</p>
<p>The behavior is not specified if the hash table is modified during the iteration.</p>

<p><b>Since</b> 4.07</p>

<p><i>val to_seq_keys</i> : <b>('a, 'b) t -&gt; 'a Seq.t</b></p>
<p>Same as <b>Seq.map fst (to_seq m)</b></p>

<p><b>Since</b> 4.07</p>

<p><i>val to_seq_values</i> : <b>('a, 'b) t -&gt; 'b Seq.t</b></p>
<p>Same as <b>Seq.map snd (to_seq m)</b></p>

<p><b>Since</b> 4.07</p>

<p><i>val add_seq</i> : <b>('a, 'b) t -&gt; ('a * 'b) Seq.t -&gt; unit</b></p>
<p>Add the given bindings to the table, using <b>MoreLabels.Hashtbl.add</b></p>

<p><b>Since</b> 4.07</p>

<p><i>val replace_seq</i> : <b>('a, 'b) t -&gt; ('a * 'b) Seq.t -&gt; unit</b></p>
<p>Add the given bindings to the table, using <b>MoreLabels.Hashtbl.replace</b></p>

<p><b>Since</b> 4.07</p>

<p><i>val of_seq</i> : <b>('a * 'b) Seq.t -&gt; ('a, 'b) t</b></p>
<p>Build a table from the given bindings. The bindings are added in the same order they appear in the sequence, using <b>MoreLabels.Hashtbl.replace_seq</b> , which means that if two pairs have the same key, only the latest one will appear in the table.</p>

<p><b>Since</b> 4.07</p>

 <h3>Functorial interface</h3>
<p>The functorial interface allows the use of specific comparison and hash functions, either for performance/security concerns, or because keys are not hashable/comparable with the polymorphic builtins.</p>
<p>For instance, one might want to specialize a table for integer keys:</p>
<pre>        module IntHash =
          struct
            type t = int
            let equal i j = i=j
            let hash i = i land max_int
          end

        module IntHashtbl = Hashtbl.Make(IntHash)

        let h = IntHashtbl.create 17 in
        IntHashtbl.add h 12 &quot;hello&quot;
      
</pre>
<p>This creates a new module <b>IntHashtbl</b> , with a new type <b>'a</b> <br/> IntHashtbl.t of tables from <b>int</b> to <b>'a</b> . In this example, <b>h</b> contains <b>string</b> values so its type is <b>string IntHashtbl.t</b> .</p>
<p>Note that the new type <b>'a IntHashtbl.t</b> is not compatible with the type <b>('a,'b) Hashtbl.t</b> of the generic interface. For example, <b>Hashtbl.length h</b> would not type-check, you must use <b>IntHashtbl.length</b> .</p>
<p><i>module type HashedType =</i> <b>sig end</b></p>

<p>The input signature of the functor <b>MoreLabels.Hashtbl.Make</b> .</p>

<p><i>module type S =</i> <b>sig end</b></p>

<p>The output signature of the functor <b>MoreLabels.Hashtbl.Make</b> .</p>

<p><i>module Make :</i> <b>(H : HashedType) -&gt; sig end</b></p>

<p>Functor building an implementation of the hashtable structure. The functor <b>Hashtbl.Make</b> returns a structure containing a type <b>key</b> of keys and a type <b>'a t</b> of hash tables associating data of type <b>'a</b> to keys of type <b>key</b> . The operations perform similarly to those of the generic interface, but use the hashing and equality functions specified in the functor argument <b>H</b> instead of generic equality and hashing. Since the hash function is not seeded, the <b>create</b> operation of the result structure always returns non-randomized hash tables.</p>

<p><i>module type SeededHashedType =</i> <b>sig end</b></p>

<p>The input signature of the functor <b>MoreLabels.Hashtbl.MakeSeeded</b> .</p>

<p><b>Since</b> 4.00</p>

<p><i>module type SeededS =</i> <b>sig end</b></p>

<p>The output signature of the functor <b>MoreLabels.Hashtbl.MakeSeeded</b> .</p>

<p><b>Since</b> 4.00</p>

<p><i>module MakeSeeded :</i> <b>(H : SeededHashedType) -&gt; sig end</b></p>

<p>Functor building an implementation of the hashtable structure. The functor <b>Hashtbl.MakeSeeded</b> returns a structure containing a type <b>key</b> of keys and a type <b>'a t</b> of hash tables associating data of type <b>'a</b> to keys of type <b>key</b> . The operations perform similarly to those of the generic interface, but use the seeded hashing and equality functions specified in the functor argument <b>H</b> instead of generic equality and hashing. The <b>create</b> operation of the result structure supports the <b>~random</b> optional parameter and returns randomized hash tables if <b>~random:true</b> is passed or if randomization is globally on (see <b>MoreLabels.Hashtbl.randomize</b> ).</p>

<p><b>Since</b> 4.00</p>

 <h3>The polymorphic hash functions</h3>
<p><i>val hash</i> : <b>'a -&gt; int</b></p>

<p><b>Hashtbl.hash x</b> associates a nonnegative integer to any value of any type. It is guaranteed that if <b>x = y</b> or <b>Stdlib.compare x y = 0</b> , then <b>hash x = hash y</b> . Moreover, <b>hash</b> always terminates, even on cyclic structures.</p>

<p><i>val seeded_hash</i> : <b>int -&gt; 'a -&gt; int</b></p>
<p>A variant of <b>MoreLabels.Hashtbl.hash</b> that is further parameterized by an integer seed.</p>

<p><b>Since</b> 4.00</p>

<p><i>val hash_param</i> : <b>int -&gt; int -&gt; 'a -&gt; int</b></p>

<p><b>Hashtbl.hash_param meaningful total x</b> computes a hash value for <b>x</b> , with the same properties as for <b>hash</b> . The two extra integer parameters <b>meaningful</b> and <b>total</b> give more precise control over hashing. Hashing performs a breadth-first, left-to-right traversal of the structure <b>x</b> , stopping after <b>meaningful</b> meaningful nodes were encountered, or <b>total</b> nodes (meaningful or not) were encountered. If <b>total</b> as specified by the user exceeds a certain value, currently 256, then it is capped to that value. Meaningful nodes are: integers; floating-point numbers; strings; characters; booleans; and constant constructors. Larger values of <b>meaningful</b> and <b>total</b> means that more nodes are taken into account to compute the final hash value, and therefore collisions are less likely to happen. However, hashing takes longer. The parameters <b>meaningful</b> and <b>total</b> govern the tradeoff between accuracy and speed. As default choices, <b>MoreLabels.Hashtbl.hash</b> and <b>MoreLabels.Hashtbl.seeded_hash</b> take <b>meaningful = 10</b> and <b>total = 100</b> .</p>

<p><i>val seeded_hash_param</i> : <b>int -&gt; int -&gt; int -&gt; 'a -&gt; int</b></p>
<p>A variant of <b>MoreLabels.Hashtbl.hash_param</b> that is further parameterized by an integer seed. Usage: <b>Hashtbl.seeded_hash_param meaningful total seed x</b> .</p>

<p><b>Since</b> 4.00</p>

 <h3>Examples</h3> <h3>Basic Example</h3>

<pre>      (* 0...99 *)
      let seq = Seq.ints 0 |&gt; Seq.take 100

      (* build from Seq.t *)
      # let tbl =
          seq
          |&gt; Seq.map (fun x -&gt; x, string_of_int x)
          |&gt; Hashtbl.of_seq
      val tbl : (int, string) Hashtbl.t = &lt;abstr&gt;

      # Hashtbl.length tbl
      - : int = 100

      # Hashtbl.find_opt tbl 32
      - : string option = Some &quot;32&quot;

      # Hashtbl.find_opt tbl 166
      - : string option = None

      # Hashtbl.replace tbl 166 &quot;one six six&quot;
      - : unit = ()

      # Hashtbl.find_opt tbl 166
      - : string option = Some &quot;one six six&quot;

      # Hashtbl.length tbl
      - : int = 101
      
</pre>
 <h3>Counting Elements</h3>
<p>Given a sequence of elements (here, a <b>Seq.t</b> ), we want to count how many times each distinct element occurs in the sequence. A simple way to do this, assuming the elements are comparable and hashable, is to use a hash table that maps elements to their number of occurrences.</p>
<p>Here we illustrate that principle using a sequence of (ascii) characters (type <b>char</b> ). We use a custom <b>Char_tbl</b> specialized for <b>char</b> .</p>

<pre>      # module Char_tbl = Hashtbl.Make(struct
          type t = char
          let equal = Char.equal
          let hash = Hashtbl.hash
        end)

      (*  count distinct occurrences of chars in [seq] *)
      # let count_chars (seq : char Seq.t) : _ list =
          let counts = Char_tbl.create 16 in
          Seq.iter
            (fun c -&gt;
              let count_c =
                Char_tbl.find_opt counts c
                |&gt; Option.value ~default:0
              in
              Char_tbl.replace counts c (count_c + 1))
            seq;
          (* turn into a list *)
          Char_tbl.fold (fun c n l -&gt; (c,n) :: l) counts []
            |&gt; List.sort (fun (c1,_)(c2,_) -&gt; Char.compare c1 c2)
      val count_chars : Char_tbl.key Seq.t -&gt; (Char.t * int) list = &lt;fun&gt;

      (* basic seq from a string *)
      # let seq = String.to_seq &quot;hello world, and all the camels in it!&quot;
      val seq : char Seq.t = &lt;fun&gt;

      # count_chars seq
      - : (Char.t * int) list =
      [(' ', 7); ('!', 1); (',', 1); ('a', 3); ('c', 1); ('d', 2); ('e', 3);
       ('h', 2); ('i', 2); ('l', 6); ('m', 1); ('n', 2); ('o', 2); ('r', 1);
       ('s', 1); ('t', 2); ('w', 1)]

      (* &quot;abcabcabc...&quot; *)
      # let seq2 =
          Seq.cycle (String.to_seq &quot;abc&quot;) |&gt; Seq.take 31
      val seq2 : char Seq.t = &lt;fun&gt;

      # String.of_seq seq2
      - : String.t = &quot;abcabcabcabcabcabcabcabcabcabca&quot;

      # count_chars seq2
      - : (Char.t * int) list = [('a', 11); ('b', 10); ('c', 10)]

    
</pre>
