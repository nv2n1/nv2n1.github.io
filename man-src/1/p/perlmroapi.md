---

title: "perlmroapi(1)"
name: "perlmroapi"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlmroapi/"
description: "perlmroapi – Perl method resolution plugin interface"
---

<p>perlmroapi – Perl method resolution plugin interface</p> <h2>DESCRIPTION</h2>
<p>As of Perl 5.10.1 there is a new interface for plugging and using method resolution orders other than the default (linear depth first search). The C3 method resolution order added in 5.10.0 has been re-implemented as a plugin, without changing its Perl-space interface.</p>
<p>Each plugin should register itself by providing the following structure</p>

<pre>    struct mro_alg {
        AV *(*resolve)(pTHX_ HV *stash, U32 level);
        const char *name;
        U16 length;
        U16 kflags;
        U32 hash;
    };
</pre>
<p>and calling &quot;Perl_mro_register&quot;:</p>

<pre>    Perl_mro_register(aTHX_ &amp;my_mro_alg);
</pre>
<dl> 
<dt>resolve</dt> 
<dd>Pointer to the linearisation function, described below.</dd> 
<dt>name</dt> 
<dd>Name of the MRO, either in ISO-8859-1 or UTF-8.</dd> 
<dt>length</dt> 
<dd>Length of the name.</dd> 
<dt>kflags</dt> 
<dd>If the name is given in UTF-8, set this to &quot;HVhek_UTF8&quot;. The value is passed direct as the parameter <i>kflags</i> to hv_common().</dd> 
<dt>hash</dt> 
<dd>A precomputed hash value for the MRO's name, or 0.</dd>
</dl> <h2>Callbacks</h2>
<p>The &quot;resolve&quot; function is called to generate a linearised ISA for the given stash, using this MRO. It is called with a pointer to the stash, and a <i>level</i> of 0. The core always sets <i>level</i> to 0 when it calls your function - the parameter is provided to allow your implementation to track depth if it needs to recurse.</p>
<p>The function should return a reference to an array containing string SVs giving the names of parent classes in order. The names of the classes should be the result of calling HvENAME() on the stash. In those cases where HvENAME() returns null, HvNAME() should be used instead.</p>
<p>The caller is responsible for incrementing the reference count of the array returned if it wants to keep the structure. Hence, if you have created a temporary value that you keep no pointer to, sv_2mortal() to ensure that it is disposed of correctly. If you have cached your return value, then return a pointer to it without changing the reference count.</p> <h2>Caching</h2>
<p>Computing MROs can be expensive. The implementation provides a cache, in which you can store a single &quot;SV *&quot;, or anything that can be cast to &quot;SV *&quot;, such as &quot;AV *&quot;. To read your private value, use the macro MRO_GET_PRIVATE_DATA(), passing it the &quot;mro_meta&quot; structure from the stash, and a pointer to your &quot;mro_alg&quot; structure:</p>

<pre>    meta = HvMROMETA(stash);
    private_sv = MRO_GET_PRIVATE_DATA(meta, &amp;my_mro_alg);
</pre>
<p>To set your private value, call Perl_mro_set_private_data():</p>

<pre>    Perl_mro_set_private_data(aTHX_ meta, &amp;c3_alg, private_sv);
</pre>
<p>The private data cache will take ownership of a reference to private_sv, much the same way that hv_store() takes ownership of a reference to the value that you pass it.</p> <h2>Examples</h2>
<p>For examples of MRO implementations, see S_mro_get_linear_isa_c3() and the &quot;BOOT:&quot; section of <i>ext/mro/mro.xs</i>, and S_mro_get_linear_isa_dfs() in <i>mro_core.c</i></p> <h2>AUTHORS</h2>
<p>The implementation of the C3 MRO and switchable MROs within the perl core was written by Brandon L Black. Nicholas Clark created the pluggable interface, refactored Brandon's implementation to work with it, and wrote this document.</p>
