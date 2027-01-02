---
title: "Devel::MAT::SV(3)"
name: "devel-mat-sv"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-sv/"
description: "\"Devel::MAT::SV\" – represent a single SV from a heap dump"
---

<p>&quot;Devel::MAT::SV&quot; – represent a single SV from a heap dump</p> <h2>DESCRIPTION</h2>
<p>Objects in this class represent individual SV variables found in the arena during a heap dump. Actual types of SV are represented by subclasses, which are documented below.</p> <h2>COMMON METHODS</h2> <h3>type</h3>
<pre>   $type = $sv-&gt;type;
</pre>
<p>Returns the major type of the SV. This is the class name minus the &quot;Devel::MAT::SV::&quot; prefix.</p> <h3>basetype</h3>
<pre>   $type = $sv-&gt;basetype;
</pre>
<p>Returns the inner perl API type of the SV. This is one of</p>

<pre>   SV AV HV CV GV LV PVIO PVFM REGEXP INVLIST OBJ
</pre> <h3>desc</h3>
<pre>   $desc = $sv-&gt;desc;
</pre>
<p>Returns a string describing the type of the SV and giving a short detail of its contents. The exact details depends on the SV type.</p> <h3>desc_addr</h3>
<pre>   $desc = $sv-&gt;desc_addr;
</pre>
<p>Returns a string describing the SV as with &quot;desc&quot; and giving its address in hex. A useful way to uniquely identify the SV when printing.</p> <h3>addr</h3>
<pre>   $addr = $sv-&gt;addr;
</pre>
<p>Returns the address of the SV</p> <h3>refcnt</h3>
<pre>   $count = $sv-&gt;refcnt;;
</pre>
<p>Returns the &quot;SvREFCNT&quot; reference count of the SV</p> <h3>refcount_adjusted</h3>
<pre>   $count = $sv-&gt;refcount_adjusted;
</pre>
<p>Returns the reference count of the SV, adjusted to take account of the fact that the &quot;SvREFCNT&quot; value of the backrefs list of a hash or weakly-referenced object is artificially high.</p> <h3>blessed</h3>
<pre>   $stash = $sv-&gt;blessed;
</pre>
<p>If the SV represents a blessed object, returns the stash SV. Otherwise returns &quot;undef&quot;.</p> <h3>symname</h3>
<pre>   $name = $sv-&gt;symname;
</pre>
<p>Called on an SV which is a member of the symbol table, this method returns the perl representation of the full symbol name, including sigil. Otherwise, returns &quot;undef&quot;.</p>
<p>A leading &quot;main::&quot; prefix is removed for symbols in packages other than &quot;main&quot;.</p> <h3>size</h3>
<pre>   $size = $sv-&gt;size;
</pre>
<p>Returns the (approximate) size in bytes of the SV</p> <h3>magic</h3>
<pre>   @magics = $sv-&gt;magic;
</pre>
<p>Returns a list of magic applied to the SV; each giving the type and target SVs as struct fields:</p>

<pre>   $type = $magic-&gt;type;
   $sv = $magic-&gt;obj;
   $sv = $magic-&gt;ptr;
   $ptr = $magic-&gt;vtbl;
</pre> <h3>magic_svs</h3>
<pre>   @svs = $sv-&gt;magic_svs;
</pre>
<p>A more efficient way to retrieve just the SVs associated with the applied magic.</p> <h3>backrefs</h3>
<pre>   $av_or_rv = $sv-&gt;backrefs;
</pre>
<p>Returns backrefs SV, which may be an AV containing the back references, or if there is only one, the REF SV itself referring to this.</p> <h3>rootname</h3>
<pre>   $rootname = $sv-&gt;rootname;
</pre>
<p>If the SV is a well-known root, this method returns its name. Otherwise returns &quot;undef&quot;.</p> <h3>outrefs</h3>
<pre>   @refs = $sv-&gt;outrefs;
</pre>
<p>Returns a list of Reference objects for each of the SVs that this one refers to, either directly by strong or weak reference, indirectly via RV, or inferred by &quot;Devel::MAT&quot; itself.</p>
<p>Each object is a structure of three fields:</p>
<dl> 
<dt>name =&gt; STRING</dt> 
<dd>A human-readable string for identification purposes.</dd> 
<dt>strength =&gt; &quot;strong&quot;|&quot;weak&quot;|&quot;indirect&quot;|&quot;inferred&quot;</dt> 
<dd>Identifies what kind of reference it is. &quot;strong&quot; references contribute to the &quot;refcount&quot; of the referrant, others do not. &quot;strong&quot; and &quot;weak&quot; references are SV addresses found directly within the referring SV structure; &quot;indirect&quot; and &quot;inferred&quot; references are extra return values added here for convenience by examining the surrounding structure.</dd> 
<dt>sv =&gt; SV</dt> 
<dd>The referrant SV itself.</dd>
</dl> <h3>outrefs_strong</h3>
<pre>   @refs = $sv-&gt;outrefs_strong;
</pre>
<p>Returns the subset of &quot;outrefs&quot; that are direct strong references.</p> <h3>outrefs_weak</h3>
<pre>   @refs = $sv-&gt;outrefs_weak;
</pre>
<p>Returns the subset of &quot;outrefs&quot; that are direct weak references.</p> <h3>outrefs_direct</h3>
<pre>   @refs = $sv-&gt;outrefs_direct;
</pre>
<p>Returns the subset of &quot;outrefs&quot; that are direct strong or weak references.</p> <h3>outrefs_indirect</h3>
<pre>   @refs = $sv-&gt;outrefs_indirect;
</pre>
<p>Returns the subset of &quot;outrefs&quot; that are indirect references via RVs.</p> <h3>outrefs_inferred</h3>
<pre>   @refs = $sv-&gt;outrefs_inferred;
</pre>
<p>Returns the subset of &quot;outrefs&quot; that are not directly stored in the SV structure, but instead inferred by &quot;Devel::MAT&quot; itself.</p> <h3>outref_named</h3>
<pre>   $ref = $sv-&gt;outref_named( $name );
</pre>
<p><i>Since version 0.49.</i></p>
<p>Looks for a reference whose name is exactly that given, and returns it if so.</p>
<p>Throws an exception if the SV has no such outref of that name.</p> <h3>maybe_outref_named</h3>
<pre>   $ref = $sv-&gt;maybe_outref_named( $name );
</pre>
<p><i>Since version 0.49.</i></p>
<p>As &quot;outref_named&quot; but returns &quot;undef&quot; if there is no such reference.</p> <h3>is_mortal</h3>
<pre>   $mortal = $sv-&gt;is_mortal;
</pre>
<p>Returns true if this SV is referenced by the temps stack.</p> <h2>IMMORTAL SVs</h2>
<p>Three special SV objects exist outside of the heap, to represent &quot;undef&quot; and boolean true and false. They are</p>
<ul> <li>Devel::MAT::SV::UNDEF</li> <li>Devel::MAT::SV::YES</li> <li>Devel::MAT::SV::NO</li>
</ul> <h2>Devel::MAT::SV::GLOB</h2>
<p>Represents a glob; an SV of type &quot;SVt_PVGV&quot;.</p> <h3>file</h3> <h3>line</h3> <h3>location</h3>
<pre>   $file = $gv-&gt;file;
   $line = $gv-&gt;line;
   $location = $gv-&gt;location;
</pre>
<p>Returns the filename, line number, or combined location (&quot;FILE line LINE&quot;) that the GV first appears at.</p> <h3>name</h3>
<pre>   $name = $gv-&gt;name;
</pre>
<p>Returns the value of the &quot;GvNAME&quot; field, for named globs.</p> <h3>stash</h3>
<pre>   $stash = $gv-&gt;stash;
</pre>
<p>Returns the stash to which the GV belongs.</p> <h3>scalar</h3> <h3>array</h3> <h3>hash</h3> <h3>code</h3> <h3>egv</h3> <h3>io</h3> <h3>form</h3>
<pre>   $sv = $gv-&gt;scalar;
   $av = $gv-&gt;array;
   $hv = $gv-&gt;hash;
   $cv = $gv-&gt;code;
   $gv = $gv-&gt;egv;
   $io = $gv-&gt;io;
   $form = $gv-&gt;form;
</pre>
<p>Return the SV in the various glob slots.</p> <h2>Devel::MAT::SV::SCALAR</h2>
<p>Represents a non-referential scalar value; an SV of any of the types up to and including &quot;SVt_PVMV&quot; (that is, &quot;IV&quot;, &quot;NV&quot;, &quot;PV&quot;, &quot;PVIV&quot;, &quot;PVNV&quot; or &quot;PVMG&quot;). This includes all numbers, integers and floats, strings, and dualvars containing multiple parts.</p> <h3>uv</h3>
<pre>   $uv = $sv-&gt;uv;
</pre>
<p>Returns the integer numeric portion as an unsigned value, if valid, or &quot;undef&quot;.</p> <h3>iv</h3>
<pre>   $iv = $sv-&gt;iv;
</pre>
<p>Returns the integer numeric portion as a signed value, if valid, or &quot;undef&quot;.</p> <h3>nv</h3>
<pre>   $nv = $sv-&gt;nv;
</pre>
<p>Returns the floating numeric portion, if valid, or &quot;undef&quot;.</p> <h3>pv</h3>
<pre>   $pv = $sv-&gt;pv;
</pre>
<p>Returns the string portion, if valid, or &quot;undef&quot;.</p> <h3>pvlen</h3>
<pre>   $pvlen = $sv-&gt;pvlen;
</pre>
<p>Returns the length of the string portion, if valid, or &quot;undef&quot;.</p> <h3>qq_pv</h3>
<pre>   $str = $sv-&gt;qq_pv( $maxlen );
</pre>
<p>Returns the PV string, if defined, suitably quoted. If $maxlen is defined and the PV is longer than this, it is truncated and &quot;...&quot; is appended after the containing quote marks.</p> <h3>ourstash</h3>
<pre>   $stash = $sv-&gt;ourstash;
</pre>
<p>Returns the stash of the SCALAR, if it is an '&quot;our&quot;' variable.</p>
<p>After perl 5.20 this is no longer used, and will return &quot;undef&quot;.</p> <h2>Devel::MAT::SV::REF</h2>
<p>Represents a referential scalar; any SCALAR-type SV with the &quot;SvROK&quot; flag set.</p> <h3>rv</h3>
<pre>   $svrv = $sv-&gt;rv;
</pre>
<p>Returns the SV referred to by the reference.</p> <h3>is_weak</h3>
<pre>   $weak = $sv-&gt;is_weak;
</pre>
<p>Returns true if the SV is a weakened RV reference.</p> <h3>ourstash</h3>
<pre>   $stash = $sv-&gt;ourstash;
</pre>
<p>Returns the stash of the SCALAR, if it is an '&quot;our&quot;' variable.</p> <h2>Devel::MAT::SV::ARRAY</h2>
<p>Represents an array; an SV of type &quot;SVt_PVAV&quot;.</p> <h3>is_unreal</h3>
<pre>   $unreal = $av-&gt;is_unreal;
</pre>
<p>Returns true if the AvREAL() flag is not set on the array - i.e. that its SV pointers do not contribute to the &quot;SvREFCNT&quot; of the SVs it points at.</p> <h3>is_backrefs</h3>
<pre>   $backrefs = $av-&gt;is_backrefs;
</pre>
<p>Returns true if the array contains the backrefs list of a hash or weakly-referenced object.</p> <h3>elems</h3>
<pre>   @svs = $av-&gt;elems;
</pre>
<p>Returns all of the element SVs in a list</p> <h3>elem</h3>
<pre>   $sv = $av-&gt;elem( $index );
</pre>
<p>Returns the SV at the given index</p> <h2>Devel::MAT::SV::PADLIST</h2>
<p>A subclass of ARRAY, this is used to represent the PADLIST of a CODE SV.</p> <h2>Devel::MAT::SV::PADNAMES</h2>
<p>A subclass of ARRAY, this is used to represent the PADNAMES of a CODE SV.</p> <h3>padname</h3>
<pre>   $padname = $padnames-&gt;padname( $padix );
</pre>
<p>Returns the name of the lexical at the given index, or &quot;undef&quot;</p> <h3>padix_from_padname</h3>
<pre>   $padix = $padnames-&gt;padix_from_padname( $padname );
</pre>
<p>Returns the index of the lexical with the given name, or &quot;undef&quot;</p> <h2>Devel::MAT::SV::PAD</h2>
<p>A subclass of ARRAY, this is used to represent a PAD of a CODE SV.</p> <h3>padcv</h3>
<pre>   $cv = $pad-&gt;padcv;
</pre>
<p>Returns the &quot;CODE&quot; SV for which this is a pad.</p> <h3>lexvars</h3>
<pre>   ( $name, $sv, $name, $sv, ... ) = $pad-&gt;lexvars;
</pre>
<p>Returns a name/value list of the lexical variables in the pad.</p> <h3>maybe_lexvar</h3>
<pre>   $sv = $pad-&gt;maybe_lexvar( $padname );
</pre>
<p><i>Since version 0.49.</i></p>
<p>Returns the SV associated with the given padname if one exists, or &quot;undef&quot; if not.</p>
<p>Used to be named &quot;lexvar&quot;.</p> <h2>Devel::MAT::SV::HASH</h2>
<p>Represents a hash; an SV of type &quot;SVt_PVHV&quot;. The &quot;Devel::MAT::SV::STASH&quot; subclass is used to represent hashes that are used as stashes.</p> <h3>keys</h3>
<pre>   @keys = $hv-&gt;keys;
</pre>
<p>Returns the set of keys present in the hash, as plain perl strings, in no particular order.</p> <h3>value</h3>
<pre>   $sv = $hv-&gt;value( $key );
</pre>
<p>Returns the SV associated with the given key</p> <h3>values</h3>
<pre>   @svs = $hv-&gt;values;
</pre>
<p>Returns all of the SVs stored as values, in no particular order (though, in an order corresponding to the order returned by &quot;keys&quot;).</p> <h2>Devel::MAT::SV::STASH</h2>
<p>Represents a hash used as a stash; an SV of type &quot;SVt_PVHV&quot; whose HvNAME() is non-NULL. This is a subclass of &quot;Devel::MAT::SV::HASH&quot;.</p> <h3>mro_linear_all</h3> <h3>mro_linearcurrent</h3> <h3>mro_nextmethod</h3> <h3>mro_isa</h3>
<pre>   $hv = $stash-&gt;mro_linear_all;
   $sv = $stash-&gt;mro_linearcurrent;
   $sv = $stash-&gt;mro_nextmethod;
   $av = $stash-&gt;mro_isa;
</pre>
<p>Returns the fields from the MRO structure</p> <h3>value_code</h3>
<pre>   $cv = $stash-&gt;value_code( $key );
</pre>
<p>Returns the CODE associated with the given symbol name, if it exists, or &quot;undef&quot; if not. This is roughly equivalent to</p>

<pre>   $cv = $stash-&gt;value( $key )-&gt;code;
</pre>
<p>Except that it is aware of the direct reference to CVs that perl 5.22 will optimise for. This method should be used in preference to the above construct.</p> <h3>stashname</h3>
<pre>   $name = $stash-&gt;stashname;
</pre>
<p>Returns the name of the stash</p> <h2>Devel::MAT::SV::CODE</h2>
<p>Represents a function or closure; an SV of type &quot;SVt_PVCV&quot;.</p> <h3>stash</h3> <h3>glob</h3> <h3>file</h3> <h3>line</h3> <h3>scope</h3> <h3>padlist</h3> <h3>constval</h3> <h3>oproot</h3> <h3>depth</h3>
<pre>   $stash = $cv-&gt;stash;
   $gv = $cv-&gt;glob;
   $filename = $cv-&gt;file;
   $line = $cv-&gt;line;
   $scope_cv = $cv-&gt;scope;
   $av = $cv-&gt;padlist;
   $sv = $cv-&gt;constval;
   $addr = $cv-&gt;oproot;
   $depth = $cv-&gt;depth;
</pre>
<p>Returns the stash, glob, filename, line number, scope, padlist, constant value, oproot or depth of the code.</p> <h3>location</h3>
<pre>   $location = $cv-&gt;location;
</pre>
<p>Returns &quot;FILE line LINE&quot; if the line is defined, or &quot;FILE&quot; if not.</p> <h3>is_clone</h3> <h3>is_cloned</h3> <h3>is_xsub</h3> <h3>is_weakoutside</h3> <h3>is_cvgv_rc</h3> <h3>is_lexical</h3>
<pre>   $clone = $cv-&gt;is_clone;
   $cloned = $cv-&gt;is_cloned;
   $xsub = $cv-&gt;is_xsub;
   $weak = $cv-&gt;is_weakoutside;
   $rc = $cv-&gt;is_cvgv_rc;
   $lexical = $cv-&gt;is_lexical;
</pre>
<p>Returns the CvCLONE(), CvCLONED(), CvISXSUB(), CvWEAKOUTSIDE(), CvCVGV_RC() and CvLEXICAL() flags.</p> <h3>protosub</h3>
<pre>   $protosub = $cv-&gt;protosub;
</pre>
<p>Returns the protosub CV, if known, for a closure CV.</p> <h3>constants</h3>
<pre>   @svs = $cv-&gt;constants;
</pre>
<p>Returns a list of the SVs used as constants or method names in the code. On ithreads perl the constants are part of the padlist structure so this list is constructed from parts of the padlist at loading time.</p> <h3>globrefs</h3>
<pre>   @svs = $cv-&gt;globrefs;
</pre>
<p>Returns a list of the SVs used as GLOB references in the code. On ithreads perl the constants are part of the padlist structure so this list is constructed from parts of the padlist at loading time.</p> <h3>padname</h3>
<pre>   $padname = $cv-&gt;padname( $padix );
</pre>
<p>Returns the name of the $padix'th lexical variable, or &quot;undef&quot; if it doesn't have a name.</p>
<p>The returned padname is a structure of the following fields:</p>

<pre>   $name = $padname-&gt;name;
   $bool = $padname-&gt;is_outer;
   $bool = $padname-&gt;is_state;
   $bool = $padname-&gt;is_lvalue;
   $bool = $padname-&gt;is_typed;
   $bool = $padname-&gt;is_our;
   $bool = $padname-&gt;is_field;
</pre> <h3>padix_from_padname</h3>
<pre>   $padix = $cv-&gt;padix_from_padname( $padname );
</pre>
<p>Returns the index of the first lexical variable with the given pad name, or &quot;undef&quot; if one does not exist.</p> <h3>max_padix</h3>
<pre>   $max_padix = $cv-&gt;max_padix;
</pre>
<p>Returns the maximum valid pad index.</p>
<p>This is typically used to create a list of potential pad indexes, such as</p>

<pre>   0 .. $cv-&gt;max_padix;
</pre>
<p>Note that since pad slots may contain things other than lexical variables, not every pad slot between 0 and this index will necessarily contain a lexical variable or have a pad name.</p> <h3>padnames_av</h3>
<pre>   $padnames_av = $cv-&gt;padnames_av;
</pre>
<p>Returns the AV reference directly which stores the pad names.</p>
<p>After perl version 5.20, this is no longer used directly and will return &quot;undef&quot;. The individual pad names themselves can still be found via the &quot;padname&quot; method.</p> <h3>pads</h3>
<pre>   @pads = $cv-&gt;pads;
</pre>
<p>Returns a list of the actual pad AVs.</p> <h3>pad</h3>
<pre>   $pad = $cv-&gt;pad( $depth );
</pre>
<p>Returns the PAD at the given depth (given by 1-based index).</p> <h3>maybe_lexvar</h3>
<pre>   $sv = $cv-&gt;maybe_lexvar( $padname, $depth );
</pre>
<p><i>Since version 0.49.</i></p>
<p>Returns the SV on the PAD associated with the given padname, at the optionally-given depth (1-based index). If <i>$depth</i><i></i> is not provided, the topmost live PAD will be used. If no variable exists of the given name returns &quot;undef&quot;.</p>
<p>Used to be called &quot;lexvar&quot;.</p> <h2>Devel::MAT::SV::IO</h2>
<p>Represents an IO handle; an SV type of &quot;SVt_PVIO&quot;.</p> <h3>ifileno</h3> <h3>ofileno</h3>
<pre>   $ifileno = $io-&gt;ifileno;
   $ofileno = $io-&gt;ofileno;
</pre>
<p>Returns the input or output file numbers.</p> <h2>Devel::MAT::SV::OBJECT</h2>
<p>Represents an object instance; an SV of type &quot;SVt_PVOBJ&quot;. These are only present in files from perls with &quot;feature 'class'&quot;.</p> <h3>fields</h3>
<pre>   @svs = $obj-&gt;fields;
</pre>
<p>Returns all the values of all the fields in a list.</p>
<p>Note that to find the names of the fields you'll have to enquire with the class</p> <h3>field</h3>
<pre>   $sv = $obj-&gt;field( $name_or_fieldix );
</pre>
<p>Returns the value of the given field; which may be specified by name or index directly.</p> <h2>Devel::MAT::SV::CLASS</h2>
<p>Represents a class; a sub-type of stash for implementing object classes. These are only present in files from perls with &quot;feature 'class'&quot;.</p> <h3>fields</h3>
<pre>   @fields = $class-&gt;fields;
</pre>
<p>Returns a list of the field definitions of the class, in declaration order. Each is a structure whose form is given below.</p> <h3>field</h3>
<pre>   $field = $class-&gt;field( $name_or_fieldix );
</pre>
<p>Returns the field definition of the given field; which may be specified by name or index directly. Throws an exception if none such exists.</p>
<p>The returned field is a structure of the following fields:</p>

<pre>   $fieldix = $field-&gt;fieldix;
   $name    = $field-&gt;name;
</pre> <h3>maybe_field</h3>
<pre>   $field = $class-&gt;maybe_field( $name_or_fieldix );
</pre>
<p><i>Since version 0.49.</i></p>
<p>Similar to &quot;field&quot; but returns undef if none such exists.</p> <h2>Devel::MAT::SV::C_STRUCT</h2>
<p>Represents a C-level c&lt;struct&gt; type.</p> <h3>fields</h3>
<pre>   @kvlist = $struct-&gt;fields;
</pre>
<p>Returns an even-sized name/value list of all the field values stored by the struct; each preceeded by its field type structure.</p> <h3>field_named</h3>
<pre>   $val = $struct-&gt;field_named( $name );
</pre>
<p>Looks for a field whose name is exactly that given, and returns its value.</p>
<p>Throws an exception if the struct has no such field of that name.</p> <h3>maybe_field_named</h3>
<pre>   $val = $struct-&gt;maybe_field_named( $name );
</pre>
<p><i>Since version 0.49.</i></p>
<p>As &quot;field_named&quot; but returns &quot;undef&quot; if there is no such field.</p> <h3>structtype</h3>
<pre>   $structtype = $struct-&gt;structtype;
</pre>
<p>Returns a metadata structure describing the type of the struct itself.</p>
<p>Has the following named accessors</p>
<dl> 
<dt>name =&gt; STRING</dt> 
<dd>The name of the struct type, as given by the dumpfile.</dd> 
<dt>fields =&gt; ARRAY[ Field ]</dt> 
<dd>An ARRAY reference containing the definitions of each field in turn</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
