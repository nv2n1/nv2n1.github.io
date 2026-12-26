---

title: "b(3)"
name: "b"
section: "3"
letter: "b"
url: "/docs/linux/man/3-b/"
description: "B – The Perl Compiler Backend"
---

<p>B – The Perl Compiler Backend</p> <h2>SYNOPSIS</h2>
<pre><code>        use B;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;B&quot; module supplies classes which allow a Perl program to delve into its own innards. It is the module used to implement the &quot;backends&quot; of the Perl compiler. Usage of the compiler does not require knowledge of this module: see the O module for the user-visible part. The &quot;B&quot; module is of use to those who want to write new compiler backends. This documentation assumes that the reader knows a fair amount about perl's internals including such things as SVs, OPs and the internal symbol table and syntax tree of a program.</p> <h2>OVERVIEW</h2>
<p>The &quot;B&quot; module contains a set of utility functions for querying the current state of the Perl interpreter; typically these functions return objects from the B::SV and B::OP classes, or their derived classes. These classes in turn define methods for querying the resulting objects about their own internal state.</p> <h2>Utility Functions</h2>
<p>The &quot;B&quot; module exports a variety of functions: some are simple utility functions, others provide a Perl program with a way to get an initial &quot;handle&quot; on an internal object.</p> <h3>Functions Returning &quot;B::SV&quot;, &quot;B::AV&quot;, &quot;B::HV&quot;, and &quot;B::CV&quot; objects</h3>
<p>For descriptions of the class hierarchy of these objects and the methods that can be called on them, see below, &quot;OVERVIEW OF CLASSES&quot; and &quot;SV-RELATED CLASSES&quot;.</p>
<dl> 
<dt>sv_undef</dt> 
<dd>Returns the SV object corresponding to the C variable &quot;sv_undef&quot;.</dd> 
<dt>sv_yes</dt> 
<dd>Returns the SV object corresponding to the C variable &quot;sv_yes&quot;.</dd> 
<dt>sv_no</dt> 
<dd>Returns the SV object corresponding to the C variable &quot;sv_no&quot;.</dd> 
<dt>svref_2object(SVREF)</dt> 
<dd>Takes a reference to any Perl value, and turns the referred-to value into an object in the appropriate B::OP-derived or B::SV-derived class. Apart from functions such as &quot;main_root&quot;, this is the primary way to get an initial &quot;handle&quot; on an internal perl data structure which can then be followed with the other access methods. <p>The returned object will only be valid as long as the underlying OPs and SVs continue to exist. Do not attempt to use the object after the underlying structures are freed.</p> </dd> 
<dt>amagic_generation</dt> 
<dd>Returns the SV object corresponding to the C variable &quot;amagic_generation&quot;. As of Perl 5.18, this is just an alias to &quot;PL_na&quot;, so its value is meaningless.</dd> 
<dt>init_av</dt> 
<dd>Returns the AV object (i.e. in class B::AV) representing INIT blocks.</dd> 
<dt>check_av</dt> 
<dd>Returns the AV object (i.e. in class B::AV) representing CHECK blocks.</dd> 
<dt>unitcheck_av</dt> 
<dd>Returns the AV object (i.e. in class B::AV) representing UNITCHECK blocks.</dd> 
<dt>begin_av</dt> 
<dd>Returns the AV object (i.e. in class B::AV) representing BEGIN blocks.</dd> 
<dt>end_av</dt> 
<dd>Returns the AV object (i.e. in class B::AV) representing END blocks.</dd> 
<dt>comppadlist</dt> 
<dd>Returns the PADLIST object (i.e. in class B::PADLIST) of the global comppadlist. In Perl 5.16 and earlier it returns an AV object (class B::AV).</dd> 
<dt>regex_padav</dt> 
<dd>Only when perl was compiled with ithreads.</dd> 
<dt>main_cv</dt> 
<dd>Return the (faked) CV corresponding to the main part of the Perl program.</dd>
</dl> <h3>Functions for Examining the Symbol Table</h3>
<dl> 
<dt>walksymtable(SYMREF, METHOD, RECURSE, PREFIX)</dt> 
<dd>Walk the symbol table starting at SYMREF and call METHOD on each symbol (a B::GV object) visited. When the walk reaches package symbols (such as &quot;Foo::&quot;) it invokes RECURSE, passing in the symbol name, and only recurses into the package if that sub returns true. <p>PREFIX is the name of the SYMREF you're walking.</p> <p>For example:</p>  <pre>  # Walk CGI's symbol table calling print_subs on each symbol.
  # Recurse only into CGI::Util::
  walksymtable(\%CGI::, 'print_subs',
               sub { $_[0] eq 'CGI::Util::' }, 'CGI::');
    </pre> <p><b>print_subs()</b> is a B::GV method you have declared. Also see &quot;B::GV Methods&quot;, below.</p> </dd>
</dl> <h3>Functions Returning &quot;B::OP&quot; objects or for walking op trees</h3>
<p>For descriptions of the class hierarchy of these objects and the methods that can be called on them, see below, &quot;OVERVIEW OF CLASSES&quot; and &quot;OP-RELATED CLASSES&quot;.</p>
<dl> 
<dt>main_root</dt> 
<dd>Returns the root op (i.e. an object in the appropriate B::OP-derived class) of the main part of the Perl program.</dd> 
<dt>main_start</dt> 
<dd>Returns the starting op of the main part of the Perl program.</dd> 
<dt>walkoptree(OP, METHOD)</dt> 
<dd>Does a tree-walk of the syntax tree based at OP and calls METHOD on each op it visits. Each node is visited before its children. If &quot;walkoptree_debug&quot; (see below) has been called to turn debugging on then the method &quot;walkoptree_debug&quot; is called on each op before METHOD is called.</dd> 
<dt>walkoptree_debug(DEBUG)</dt> 
<dd>Returns the current debugging flag for &quot;walkoptree&quot;. If the optional DEBUG argument is non-zero, it sets the debugging flag to that. See the description of &quot;walkoptree&quot; above for what the debugging flag does.</dd>
</dl> <h3>Miscellaneous Utility Functions</h3>
<dl> 
<dt>ppname(OPNUM)</dt> 
<dd>Return the PP function name (e.g. &quot;pp_add&quot;) of op number OPNUM.</dd> 
<dt>hash(STR)</dt> 
<dd>Returns a string in the form &quot;0x...&quot; representing the value of the internal hash function used by perl on string STR.</dd> 
<dt>cast_I32(I)</dt> 
<dd>Casts I to the internal I32 type used by that perl.</dd> 
<dt>minus_c</dt> 
<dd>Does the equivalent of the &quot;-c&quot; command-line option. Obviously, this is only useful in a BEGIN block or else the flag is set too late.</dd> 
<dt>cstring(STR)</dt> 
<dd>Returns a double-quote-surrounded escaped version of STR which can be used as a string in C source code.</dd> 
<dt>perlstring(STR)</dt> 
<dd>Returns a double-quote-surrounded escaped version of STR which can be used as a string in Perl source code.</dd> 
<dt>safename(STR)</dt> 
<dd>This function returns the string with the first character modified if it is a control character. It converts it to ^X format first, so that &quot;\cG&quot; becomes &quot;^G&quot;. This is used internally by B::GV::SAFENAME, but you can call it directly.</dd> 
<dt>class(OBJ)</dt> 
<dd>Returns the class of an object without the part of the classname preceding the first &quot;::&quot;. This is used to turn &quot;B::UNOP&quot; into &quot;UNOP&quot; for example.</dd> 
<dt>threadsv_names</dt> 
<dd>This used to provide support for the old 5.005 threading module. It now does nothing.</dd>
</dl> <h3>Exported utility variables</h3>
<dl> 
<dt>@optype</dt> 
<dd> <pre>  my $op_type = $optype[$op_type_num];
    </pre> <p>A simple mapping of the op type number to its type (like 'COP' or 'BINOP').</p> </dd> 
<dt>@specialsv_name</dt> 
<dd> <pre>  my $sv_name = $specialsv_name[$sv_index];
    </pre> <p>Certain SV types are considered 'special'. They're represented by B::SPECIAL and are referred to by a number from the specialsv_list. This array maps that number back to the name of the SV (like 'Nullsv' or '&amp;PL_sv_undef').</p> </dd>
</dl> <h2>OVERVIEW OF CLASSES</h2>
<p>The C structures used by Perl's internals to hold SV and OP information (PVIV, AV, HV, ..., OP, SVOP, UNOP, ...) are modelled on a class hierarchy and the &quot;B&quot; module gives access to them via a true object hierarchy. Structure fields which point to other objects (whether types of SV or types of OP) are represented by the &quot;B&quot; module as Perl objects of the appropriate class.</p>
<p>The bulk of the &quot;B&quot; module is the methods for accessing fields of these structures.</p>
<p>Note that all access is read-only. You cannot modify the internals by using this module. Also, note that the B::OP and B::SV objects created by this module are only valid for as long as the underlying objects exist; their creation doesn't increase the reference counts of the underlying objects. Trying to access the fields of a freed object will give incomprehensible results, or worse.</p> <h3>SV-RELATED CLASSES</h3>
<p>B::IV, B::NV, B::PV, B::PVIV, B::PVNV, B::PVMG, B::PVLV, B::AV, B::HV, B::CV, B::GV, B::FM, B::IO. These classes correspond in the obvious way to the underlying C structures of similar names. The inheritance hierarchy mimics the underlying C &quot;inheritance&quot;:</p>

<pre>                           B::SV
                             |
                +------------+------------+
                |            |            |
              B::PV        B::IV        B::NV
               /  \         /           /
              /    \       /           /
        B::INVLIST  B::PVIV           /
                         \           /
                          \         /
                           \       /
                            B::PVNV
                               |
                               |
                            B::PVMG
                               |
           +-------+-------+---+---+-------+-------+
           |       |       |       |       |       |
         B::AV   B::GV   B::HV   B::CV   B::IO B::REGEXP
                   |               |
                   |               |
                B::PVLV          B::FM
</pre>
<p>Access methods correspond to the underlying C macros for field access, usually with the leading &quot;class indication&quot; prefix removed (Sv, Av, Hv, ...). The leading prefix is only left in cases where its removal would cause a clash in method name. For example, &quot;GvREFCNT&quot; stays as-is since its abbreviation would clash with the &quot;superclass&quot; method &quot;REFCNT&quot; (corresponding to the C function &quot;SvREFCNT&quot;).</p> <h3>B::SV Methods</h3>
<dl> 
<dt>REFCNT</dt> 
 
<dt>FLAGS</dt> 
 
<dt>IsBOOL</dt> 
<dd>Returns true if the SV is a boolean (true or false). You can then use &quot;TRUE&quot; to check if the value is true or false.  <pre>    my $something = ( 1 == 1 ) # boolean true
                 || ( 1 == 0 ) # boolean false
                 || 42         # IV true
                 || 0;         # IV false
    my $sv = B::svref_2object(\$something);
    say q[Not a boolean value]
        if ! $sv-&gt;IsBOOL;
    say q[This is a boolean with value: true]
        if   $sv-&gt;IsBOOL &amp;&amp; $sv-&gt;TRUE_nomg;
    say q[This is a boolean with value: false]
        if   $sv-&gt;IsBOOL &amp;&amp; ! $sv-&gt;TRUE_nomg;
    </pre> </dd> 
<dt>object_2svref</dt> 
<dd>Returns a reference to the regular scalar corresponding to this B::SV object. In other words, this method is the inverse operation to the <b>svref_2object()</b> subroutine. This scalar and other data it points at should be considered read-only: modifying them is neither safe nor guaranteed to have a sensible effect.</dd> 
<dt>TRUE</dt> 
<dd>Returns a boolean indicating hether Perl would evaluate the SV as true or false. <p><b>Warning</b> this call performs 'get' magic. If you only want to check the nature of this SV use &quot;TRUE_nomg&quot; helper.</p> <p>This is an alias for SvTRUE($sv).</p> </dd> 
<dt>TRUE_nomg</dt> 
<dd>Check if the value is true (do not perform 'get' magic). Returns a boolean indicating whether Perl would evaluate the SV as true or false. <p>This is an alias for SvTRUE_nomg($sv).</p> </dd>
</dl> <h3>B::IV Methods</h3>
<dl> 
<dt>IV</dt> 
<dd>Returns the value of the IV, <i>interpreted as</i> <i>a signed integer</i>. This will be misleading if &quot;FLAGS &amp; SVf_IVisUV&quot;. Perhaps you want the &quot;int_value&quot; method instead?</dd> 
<dt>IVX</dt> 
 
<dt>UVX</dt> 
 
<dt>int_value</dt> 
<dd>This method returns the value of the IV as an integer. It differs from &quot;IV&quot; in that it returns the correct value regardless of whether it's stored signed or unsigned.</dd> 
<dt>needs64bits</dt> 
 
<dt>packiv</dt> 

</dl> <h3>B::NV Methods</h3>
<dl> 
<dt>NV</dt> 
 
<dt>NVX</dt> 
 
<dt>COP_SEQ_RANGE_LOW</dt> 
 
<dt>COP_SEQ_RANGE_HIGH</dt> 
<dd>These last two are only valid for pad name SVs. They only existed in the B::NV class before Perl 5.22. In 5.22 they were moved to the B::PADNAME class.</dd>
</dl> <h3>B::RV Methods</h3>
<dl> 
<dt>RV</dt> 

</dl> <h3>B::PV Methods</h3>
<dl> 
<dt>PV</dt> 
<dd>This method is the one you usually want. It constructs a string using the length and offset information in the struct: for ordinary scalars it will return the string that you'd see from Perl, even if it contains null characters.</dd> 
<dt>RV</dt> 
<dd>Same as B::RV::RV, except that it will <b>die()</b> if the PV isn't a reference.</dd> 
<dt>PVX</dt> 
<dd>This method is less often useful. It assumes that the string stored in the struct is null-terminated, and disregards the length information. <p>It is the appropriate method to use if you need to get the name of a lexical variable from a padname array. Lexical variable names are always stored with a null terminator, and the length field (CUR) is overloaded for other purposes and can't be relied on here.</p> </dd> 
<dt>CUR</dt> 
<dd>This method returns the internal length field, which consists of the number of internal bytes, not necessarily the number of logical characters.</dd> 
<dt>LEN</dt> 
<dd>This method returns the number of bytes allocated (via malloc) for storing the string. This is 0 if the scalar does not &quot;own&quot; the string.</dd>
</dl> <h3>B::PVMG Methods</h3>
<dl> 
<dt>MAGIC</dt> 
 
<dt>SvSTASH</dt> 

</dl> <h3>B::MAGIC Methods</h3>
<dl> 
<dt>MOREMAGIC</dt> 
 
<dt>precomp</dt> 
<dd>Only valid on r-magic, returns the string that generated the regexp.</dd> 
<dt>PRIVATE</dt> 
 
<dt>TYPE</dt> 
 
<dt>FLAGS</dt> 
 
<dt>OBJ</dt> 
<dd>Will <b>die()</b> if called on r-magic.</dd> 
<dt>PTR</dt> 
 
<dt>REGEX</dt> 
<dd>Only valid on r-magic, returns the integer value of the REGEX stored in the MAGIC.</dd>
</dl> <h3>B::INVLIST Methods</h3>
<dl> 
<dt>prev_index</dt> 
<dd>Returns the cache result of previous <b>invlist_search()</b> (internal usage)</dd> 
<dt>is_offset</dt> 
<dd>Returns a boolean value (0 or 1) to know if the invlist is using an offset. When false the list begins with the code point U+0000. When true the list begins with the following elements.</dd> 
<dt>array_len</dt> 
<dd>Returns an integer with the size of the array used to define the invlist.</dd> 
<dt>get_invlist_array</dt> 
<dd>This method returns a list of integers representing the array used by the invlist. Note: this cannot be used while in middle of iterating on an invlist and croaks.</dd>
</dl> <h3>B::PVLV Methods</h3>
<dl> 
<dt>TARGOFF</dt> 
 
<dt>TARGLEN</dt> 
 
<dt>TYPE</dt> 
 
<dt>TARG</dt> 

</dl> <h3>B::BM Methods</h3>
<dl> 
<dt>USEFUL</dt> 
 
<dt>PREVIOUS</dt> 
 
<dt>RARE</dt> 
 
<dt>TABLE</dt> 

</dl> <h3>B::REGEXP Methods</h3>
<dl> 
<dt>REGEX</dt> 
 
<dt>precomp</dt> 
 
<dt>qr_anoncv</dt> 
 
<dt>compflags</dt> 
<dd>The last two were added in Perl 5.22.</dd>
</dl> <h3>B::GV Methods</h3>
<dl> 
<dt>is_empty</dt> 
<dd>This method returns TRUE if the GP field of the GV is NULL.</dd> 
<dt>NAME</dt> 
 
<dt>SAFENAME</dt> 
<dd>This method returns the name of the glob, but if the first character of the name is a control character, then it converts it to ^X first, so that *^G would return &quot;^G&quot; rather than &quot;\cG&quot;. <p>It's useful if you want to print out the name of a variable. If you restrict yourself to globs which exist at compile-time then the result ought to be unambiguous, because code like &quot;${&quot;^G&quot;} = 1&quot; is compiled as two ops - a constant string and a dereference (rv2gv) - so that the glob is created at runtime.</p> <p>If you're working with globs at runtime, and need to disambiguate *^G from *{&quot;^G&quot;}, then you should use the raw NAME method.</p> </dd> 
<dt>STASH</dt> 
 
<dt>SV</dt> 
 
<dt>IO</dt> 
 
<dt>FORM</dt> 
 
<dt>AV</dt> 
 
<dt>HV</dt> 
 
<dt>EGV</dt> 
 
<dt>CV</dt> 
 
<dt>CVGEN</dt> 
 
<dt>LINE</dt> 
 
<dt>FILE</dt> 
 
<dt>FILEGV</dt> 
 
<dt>GvREFCNT</dt> 
 
<dt>FLAGS</dt> 
 
<dt>GPFLAGS</dt> 
<dd>This last one is present only in perl 5.22.0 and higher.</dd>
</dl> <h3>B::IO Methods</h3>
<p>B::IO objects derive from IO objects and you will get more information from the IO object itself.</p>
<p>For example:</p>

<pre>  $gvio = B::svref_2object(\*main::stdin)-&gt;IO;
  $IO = $gvio-&gt;object_2svref();
  $fd = $IO-&gt;fileno();
</pre>
<dl> 
<dt>LINES</dt> 
 
<dt>PAGE</dt> 
 
<dt>PAGE_LEN</dt> 
 
<dt>LINES_LEFT</dt> 
 
<dt>TOP_NAME</dt> 
 
<dt>TOP_GV</dt> 
 
<dt>FMT_NAME</dt> 
 
<dt>FMT_GV</dt> 
 
<dt>BOTTOM_NAME</dt> 
 
<dt>BOTTOM_GV</dt> 
 
<dt>SUBPROCESS</dt> 
 
<dt>IoTYPE</dt> 
<dd>A character symbolizing the type of IO Handle.  <pre>  -     STDIN/OUT
  I     STDIN/OUT/ERR
  &lt;     read-only
  &gt;     write-only
  a     append
  +     read and write
  s     socket
  |     pipe
  I     IMPLICIT
  #     NUMERIC
  space closed handle
  \0    closed internal handle
    </pre> </dd> 
<dt>IoFLAGS</dt> 
 
<dt>IsSTD</dt> 
<dd>Takes one argument ( 'stdin' | 'stdout' | 'stderr' ) and returns true if the IoIFP of the object is equal to the handle whose name was passed as argument; i.e., $io-&gt;IsSTD('stderr') is true if IoIFP($io) == <b>PerlIO_stderr()</b>.</dd>
</dl> <h3>B::AV Methods</h3>
<dl> 
<dt>FILL</dt> 
 
<dt>MAX</dt> 
 
<dt>ARRAY</dt> 
 
<dt>ARRAYelt</dt> 
<dd>Like &quot;ARRAY&quot;, but takes an index as an argument to get only one element, rather than a list of all of them.</dd>
</dl> <h3>B::CV Methods</h3>
<dl> 
<dt>STASH</dt> 
 
<dt>START</dt> 
 
<dt>ROOT</dt> 
 
<dt>GV</dt> 
 
<dt>FILE</dt> 
 
<dt>DEPTH</dt> 
 
<dt>PADLIST</dt> 
<dd>Returns a B::PADLIST object.</dd> 
<dt>OUTSIDE</dt> 
 
<dt>OUTSIDE_SEQ</dt> 
 
<dt>XSUB</dt> 
 
<dt>XSUBANY</dt> 
<dd>For constant subroutines, returns the constant SV returned by the subroutine.</dd> 
<dt>CvFLAGS</dt> 
 
<dt>const_sv</dt> 
 
<dt>NAME_HEK</dt> 
<dd>Returns the name of a lexical sub, otherwise &quot;undef&quot;.</dd>
</dl> <h3>B::HV Methods</h3>
<dl> 
<dt>FILL</dt> 
 
<dt>MAX</dt> 
 
<dt>KEYS</dt> 
 
<dt>RITER</dt> 
 
<dt>NAME</dt> 
 
<dt>ARRAY</dt> 

</dl> <h3>OP-RELATED CLASSES</h3>
<p>&quot;B::OP&quot;, &quot;B::UNOP&quot;, &quot;B::UNOP_AUX&quot;, &quot;B::BINOP&quot;, &quot;B::LOGOP&quot;, &quot;B::LISTOP&quot;, &quot;B::PMOP&quot;, &quot;B::SVOP&quot;, &quot;B::PADOP&quot;, &quot;B::PVOP&quot;, &quot;B::LOOP&quot;, &quot;B::COP&quot;, &quot;B::METHOP&quot;.</p>
<p>These classes correspond in the obvious way to the underlying C structures of similar names. The inheritance hierarchy mimics the underlying C &quot;inheritance&quot;:</p>

<pre>                                 B::OP
                                   |
                   +----------+---------+--------+-------+---------+
                   |          |         |        |       |         |
                B::UNOP    B::SVOP  B::PADOP  B::COP  B::PVOP  B::METHOP
                   |
               +---+---+---------+
               |       |         |
           B::BINOP  B::LOGOP  B::UNOP_AUX
               |
               |
           B::LISTOP
               |
           +---+---+
           |       |
        B::LOOP   B::PMOP
</pre>
<p>Access methods correspond to the underlying C structure field names, with the leading &quot;class indication&quot; prefix (&quot;op_&quot;) removed.</p> <h3>B::OP Methods</h3>
<p>These methods get the values of similarly named fields within the OP data structure. See top of &quot;op.h&quot; for more info.</p>
<dl> 
<dt>next</dt> 
 
<dt>sibling</dt> 
 
<dt>parent</dt> 
<dd>Returns the OP's parent. If it has no parent, or if your perl wasn't built with &quot;-DPERL_OP_PARENT&quot;, returns NULL. <p>Note that the global variable $B::OP::does_parent is undefined on older perls that don't support the &quot;parent&quot; method, is defined but false on perls that support the method but were built without &quot;-DPERL_OP_PARENT&quot;, and is true otherwise.</p> </dd> 
<dt>name</dt> 
<dd>This returns the op name as a string (e.g. &quot;add&quot;, &quot;rv2av&quot;).</dd> 
<dt>ppaddr</dt> 
<dd>This returns the function name as a string (e.g. &quot;PL_ppaddr[OP_ADD]&quot;, &quot;PL_ppaddr[OP_RV2AV]&quot;).</dd> 
<dt>desc</dt> 
<dd>This returns the op description from the global C PL_op_desc array (e.g. &quot;addition&quot; &quot;array deref&quot;).</dd> 
<dt>targ</dt> 
 
<dt>type</dt> 
 
<dt>opt</dt> 
 
<dt>flags</dt> 
 
<dt>private</dt> 
 
<dt>spare</dt> 

</dl> <h3>B::UNOP Method</h3>
<dl> 
<dt>first</dt> 

</dl> <h3>B::UNOP_AUX Methods (since 5.22)</h3>
<dl> 
<dt>aux_list(cv)</dt> 
<dd>This returns a list of the elements of the op's aux data structure, or a null list if there is no aux. What will be returned depends on the object's type, but will typically be a collection of &quot;B::IV&quot;, &quot;B::GV&quot;, etc. objects. &quot;cv&quot; is the &quot;B::CV&quot; object representing the sub that the op is contained within.</dd> 
<dt>string(cv)</dt> 
<dd>This returns a textual representation of the object (likely to b useful for deparsing and debugging), or an empty string if the op type doesn't support this. &quot;cv&quot; is the &quot;B::CV&quot; object representing the sub that the op is contained within.</dd>
</dl> <h3>B::BINOP Method</h3>
<dl> 
<dt>last</dt> 

</dl> <h3>B::LOGOP Method</h3>
<dl> 
<dt>other</dt> 

</dl> <h3>B::LISTOP Method</h3>
<dl> 
<dt>children</dt> 

</dl> <h3>B::PMOP Methods</h3>
<dl> 
<dt>pmreplroot</dt> 
 
<dt>pmreplstart</dt> 
 
<dt>pmflags</dt> 
 
<dt>precomp</dt> 
 
<dt>pmoffset</dt> 
<dd>Only when perl was compiled with ithreads.</dd> 
<dt>code_list</dt> 
<dd>Since perl 5.17.1</dd> 
<dt>pmregexp</dt> 
<dd>Added in perl 5.22, this method returns the B::REGEXP associated with the op. While PMOPs do not actually have &quot;pmregexp&quot; fields under threaded builds, this method returns the regexp under threads nonetheless, for convenience.</dd>
</dl> <h3>B::SVOP Methods</h3>
<dl> 
<dt>sv</dt> 
 
<dt>gv</dt> 

</dl> <h3>B::PADOP Method</h3>
<dl> 
<dt>padix</dt> 

</dl> <h3>B::PVOP Method</h3>
<dl> 
<dt>pv</dt> 

</dl> <h3>B::LOOP Methods</h3>
<dl> 
<dt>redoop</dt> 
 
<dt>nextop</dt> 
 
<dt>lastop</dt> 

</dl> <h3>B::COP Methods</h3>
<p>The &quot;B::COP&quot; class is used for &quot;nextstate&quot; and &quot;dbstate&quot; ops. As of Perl 5.22, it is also used for &quot;null&quot; ops that started out as COPs.</p>
<dl> 
<dt>label</dt> 
 
<dt>stash</dt> 
 
<dt>stashpv</dt> 
 
<dt>stashoff (threaded only)</dt> 
 
<dt>file</dt> 
 
<dt>cop_seq</dt> 
 
<dt>line</dt> 
 
<dt>warnings</dt> 
 
<dt>io</dt> 
 
<dt>hints</dt> 
 
<dt>hints_hash</dt> 

</dl> <h3>B::METHOP Methods (Since Perl 5.22)</h3>
<dl> 
<dt>first</dt> 
 
<dt>meth_sv</dt> 

</dl> <h3>PAD-RELATED CLASSES</h3>
<p>Perl 5.18 introduced a new class, B::PADLIST, returned by B::CV's &quot;PADLIST&quot; method.</p>
<p>Perl 5.22 introduced the B::PADNAMELIST and B::PADNAME classes.</p> <h3>B::PADLIST Methods</h3>
<dl> 
<dt>MAX</dt> 
 
<dt>ARRAY</dt> 
<dd>A list of pads. The first one is a B::PADNAMELIST containing the names. The rest are currently B::AV objects, but that could change in future versions.</dd> 
<dt>ARRAYelt</dt> 
<dd>Like &quot;ARRAY&quot;, but takes an index as an argument to get only one element, rather than a list of all of them.</dd> 
<dt>NAMES</dt> 
<dd>This method, introduced in 5.22, returns the B::PADNAMELIST. It is equivalent to &quot;ARRAYelt&quot; with a 0 argument.</dd> 
<dt>REFCNT</dt> 
 
<dt>id</dt> 
<dd>This method, introduced in 5.22, returns an ID shared by clones of the same padlist.</dd> 
<dt>outid</dt> 
<dd>This method, also added in 5.22, returns the ID of the outer padlist.</dd>
</dl> <h3>B::PADNAMELIST Methods</h3>
<dl> 
<dt>MAX</dt> 
 
<dt>ARRAY</dt> 
 
<dt>ARRAYelt</dt> 
<dd>These two methods return the pad names, using B::SPECIAL objects for null pointers and B::PADNAME objects otherwise.</dd> 
<dt>REFCNT</dt> 

</dl> <h3>B::PADNAME Methods</h3>
<dl> 
<dt>PV</dt> 
 
<dt>PVX</dt> 
 
<dt>LEN</dt> 
 
<dt>REFCNT</dt> 
 
<dt>GEN</dt> 
 
<dt>FLAGS</dt> 
<dd>For backward-compatibility, if the PADNAMEt_OUTER flag is set, the FLAGS method adds the SVf_FAKE flag, too.</dd> 
<dt>TYPE</dt> 
<dd>A B::HV object representing the stash for a typed lexical.</dd> 
<dt>SvSTASH</dt> 
<dd>A backward-compatibility alias for TYPE.</dd> 
<dt>OURSTASH</dt> 
<dd>A B::HV object representing the stash for 'our' variables.</dd> 
<dt>PROTOCV</dt> 
<dd>The prototype CV for a 'my' sub.</dd> 
<dt>COP_SEQ_RANGE_LOW</dt> 
 
<dt>COP_SEQ_RANGE_HIGH</dt> 
<dd>Sequence numbers representing the scope within which a lexical is visible. Meaningless if PADNAMEt_OUTER is set.</dd> 
<dt>PARENT_PAD_INDEX</dt> 
<dd>Only meaningful if PADNAMEt_OUTER is set.</dd> 
<dt>PARENT_FAKELEX_FLAGS</dt> 
<dd>Only meaningful if PADNAMEt_OUTER is set.</dd> 
<dt>IsUndef</dt> 
<dd>Returns a boolean value to check if the padname is PL_padname_undef.</dd>
</dl> <h3>$B::overlay</h3>
<p>Although the optree is read-only, there is an overlay facility that allows you to override what values the various B::*OP methods return for a particular op. $B::overlay should be set to reference a two-deep hash: indexed by OP address, then method name. Whenever a an op method is called, the value in the hash is returned if it exists. This facility is used by B::Deparse to &quot;undo&quot; some optimisations. For example:</p>

<pre>    local $B::overlay = {};
    ...
    if ($op-&gt;name eq &quot;foo&quot;) {
        $B::overlay-&gt;{$$op} = {
                name =&gt; 'bar',
                next =&gt; $op-&gt;next-&gt;next,
        };
    }
    ...
    $op-&gt;name # returns &quot;bar&quot;
    $op-&gt;next # returns the next op but one
</pre> <h2>AUTHOR</h2>
<p>Malcolm Beattie, &quot;mbeattie@sable.ox.ac.uk&quot;</p>
