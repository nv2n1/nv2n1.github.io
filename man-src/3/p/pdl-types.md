---
title: "PDL::Types(3)"
name: "pdl-types"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-types/"
description: "PDL::Types – define fundamental PDL Datatypes"
---

<p>PDL::Types – define fundamental PDL Datatypes</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL::Types;
 $pdl = ushort( 2.0, 3.0 );
 print "The actual c type used to store ushort's is '" .
    $pdl-&gt;type-&gt;realctype() . "'\n";
 The actual c type used to store ushort's is 'unsigned short'</code></pre><h2>DESCRIPTION</h2>
<p>Internal module - holds all the PDL Type info. The type info can be accessed easily using the &quot;PDL::Type&quot; object returned by the type method as shown in the synopsis.</p>
<p>Skip to the end of this document to find out how to change the set of types supported by PDL.</p> <h2>FUNCTIONS</h2>
<p>A number of functions are available for module writers to get/process type information. These are used in various places (e.g. &quot;PDL::PP&quot;, &quot;PDL::Core&quot;) to generate the appropriate type loops, etc.</p> <h3>typesrtkeys</h3>
<p>Returns an array of keys of typehash sorted in order of type complexity</p>

<pre> pdl&gt; @typelist = PDL::Types::typesrtkeys;
 pdl&gt; print @typelist;
 PDL_SB PDL_B PDL_S PDL_US PDL_L PDL_UL PDL_IND PDL_ULL PDL_LL PDL_F PDL_D PDL_LD PDL_CF PDL_CD PDL_CLD
</pre> <h3>ppdefs</h3>
<p>Returns an array of pp symbols for all real types. This informs the default &quot;GenericTypes&quot; for &quot;pp_def&quot; functions, making support for complex types require an &quot;opt-in&quot;.</p>

<pre> pdl&gt; print PDL::Types::ppdefs
 A B S U L K N P Q F D E
</pre> <h3>ppdefs_complex</h3>
<p>Returns an array of pp symbols for all complex types.</p>

<pre> pdl&gt; print PDL::Types::ppdefs_complex
 G C H
</pre> <h3>ppdefs_all</h3>
<p>Returns an array of pp symbols for all types including complex.</p>

<pre> pdl&gt; print PDL::Types::ppdefs_all
 A B S U L K N P Q F D E G C H
</pre> <h3>typesynonyms</h3>
<p>return type related synonym definitions to be included in pdl.h . This routine must be updated to include new types as required. Mostly the automatic updating should take care of the vital things.</p> <h2>PDL TYPES OVERVIEW</h2>
<p>As of 2.065, PDL supports these types:</p>
<dl> 
<dt>SByte</dt> 
<dd>Signed 8-bit value.</dd> 
<dt>Byte</dt> 
<dd>Unsigned 8-bit value.</dd> 
<dt>Short</dt> 
<dd>Signed 16-bit value.</dd> 
<dt>UShort</dt> 
<dd>Unsigned 16-bit value.</dd> 
<dt>Long</dt> 
<dd>Signed 32-bit value.</dd> 
<dt>ULong</dt> 
<dd>Unsigned 32-bit value.</dd> 
<dt>Indx</dt> 
<dd>Signed value, same size as a pointer on the system in use.</dd> 
<dt>ULongLong</dt> 
<dd>Unsigned 64-bit value.</dd> 
<dt>LongLong</dt> 
<dd>Signed 64-bit value.</dd> 
<dt>Float</dt> 
<dd>IEEE 754 &lt;https://en.wikipedia.org/wiki/IEEE_754&gt; single-precision real floating-point value.</dd> 
<dt>Double</dt> 
<dd>IEEE 754 double-precision real value.</dd> 
<dt>LDouble</dt> 
<dd>A C99 &quot;long double&quot;, defined as &quot;at least as precise as a double&quot;, but often more precise.</dd> 
<dt>CFloat</dt> 
<dd>A C99 complex single-precision floating-point value.</dd> 
<dt>CDouble</dt> 
<dd>A C99 complex double-precision floating-point value.</dd> 
<dt>CLDouble</dt> 
<dd>A C99 complex &quot;long double&quot; - see above for description.</dd>
</dl>
<p>As of 2.099, documentation for PDL::Type is separate. See there for more.</p> <h2>DEVELOPER NOTES ON ADDING/REMOVING TYPES</h2>
<p>You can change the types that PDL knows about by editing entries in the definition of the variable @types that appears close to the top of the file <i>lib/PDL/Types.pm</i>.</p> <h3>Format of a type entry</h3>
<p>Each entry in the @HASHES array is a hash reference. Here is an example taken from the actual code that defines the &quot;ushort&quot; type:</p>

<pre>  {
    identifier =&gt; 'US',
    onecharident =&gt; 'U',   # only needed if different from identifier
    ctype =&gt; 'PDL_Ushort',
    realctype =&gt; 'unsigned short',
    ppforcetype =&gt; 'ushort',
    usenan =&gt; 0,
    packtype =&gt; 'S*',
    defbval =&gt; 'USHRT_MAX',
    real=&gt;1,
    integer=&gt;1,
    unsigned=&gt;1,
  },
</pre>
<p>Before we start to explain the fields please take this important message on board: <i>entries must be listed in order of increasing complexity</i>. This is critical to ensure that PDL's type conversion works correctly. Basically, a less complex type will be converted to a more complex type as required.</p> <h3>Fields in a type entry</h3>
<p>Each type entry has a number of required and optional entry.</p>
<p>A list of all the entries:</p>
<ul> <li>identifier <p><i>Required</i>. A short sequence of uppercase letters that identifies this type uniquely. More than three characters is probably overkill.</p> </li> <li>onecharident <p><i>Optional</i>. Only required if the &quot;identifier&quot; has more than one character. This should be a unique uppercase character that will be used to reference this type in PP macro expressions of the &quot;TBSULFD&quot; type - see &quot;$T&quot; in PDL::PP.</p> </li> <li>ctype <p><i>Required</i>. The &quot;typedef&quot;ed name that will be used to access this type from C code.</p> </li> <li>realctype <p><i>Required</i>. The C compiler type that is used to implement this type. For portability reasons this one might be platform dependent.</p> </li> <li>ppforcetype <p><i>Required</i>. The type name used in PP signatures to refer to this type.</p> </li> <li>usenan <p><i>Required</i>. Flag that signals if this type has to deal with NaN issues. Generally only required for floating point types.</p> </li> <li>packtype <p><i>Required</i>. The Perl pack type used to pack Perl values into the machine representation for this type. For details see &quot;perldoc -f pack&quot;.</p> </li> <li>integer <p><i>Required</i>. Boolean - is this an integer type?</p> </li> <li>unsigned <p><i>Required</i>. Boolean - is this an unsigned type?</p> </li> <li>real <p><i>Required</i>. Boolean - is this a real (not complex) type?</p> </li> <li>realversion <p>String - the real version of this type (e.g. cdouble -&gt; 'D').</p> </li> <li>complexversion <p>String - the complex version of this type (e.g. double -&gt; 'C').</p> </li>
</ul>
<p>Also have a look at the entries at the top of <i>lib/PDL/Types.pm</i>.</p> <h3>Other things you need to do</h3>
<p>You need to check modules that do I/O (generally in the <i>IO</i> part of the directory tree). In the future we might add fields to type entries to automate this. This requires changes to those IO modules first though.</p>
<p>You may also need to update any type macros in PP files (i.e. &quot;$TBSULFD...&quot;) to reflect the new type - PP will throw an error if you have a &quot;$T...&quot; macro which misses types supported by the operation.</p>
