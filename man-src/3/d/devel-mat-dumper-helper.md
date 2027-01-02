---
title: "Devel::MAT::Dumper::Helper(3)"
name: "devel-mat-dumper-helper"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-dumper-helper/"
description: "\"Devel::MAT::Dumper::Helper\" – give XS modules extensions for memory dumping"
---

<p>&quot;Devel::MAT::Dumper::Helper&quot; – give XS modules extensions for memory dumping</p> <h2>SYNOPSIS</h2>
<p>In Build.PL</p><pre><code>   if( eval { require Devel::MAT::Dumper::Helper } ) {
      Devel::MAT::Dumper::Helper-&gt;extend_module_build( $build );
   }</code></pre><p>In your module's XS source:</p><pre><code>   #ifdef HAVE_DMD_HELPER
   #  define WANT_DMD_API_044
   #  include "DMD_helper.h"
   #endif
   ...
   #ifdef HAVE_DMD_HELPER
   static int dumpstruct(pTHX_ DMDContext *ctx, const SV *sv)
   {
     int ret = 0;
     ret += DMD_ANNOTATE_SV(sv, another_sv,
       "the description of this field");
     ...
     return ret;
   }
   static int dumpmagic(pTHX_ DMDContext *ctx, const SV *sv, MAGIC *mg)
   {
     int ret = 0;
     ret += DMD_ANNOTATE_SV(sv, another_sv,
       "the description of this field");
     ...
     return ret;
   }
   #endif
   ...
   BOOT:
   #ifdef HAVE_DMD_HELPER
     DMD_SET_PACKAGE_HELPER("My::Package", dumpstruct);
     DMD_SET_MAGIC_HELPER(&amp;vtbl, dumpmagic);
   #endif</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a build-time helper to assist in writing XS modules that can provide extra information to a Devel::MAT heap dump file when dumping data structures relating to that module.</p>
<p>Following the example in the &quot;SYNOPSIS&quot; section above, the &quot;dumpstruct&quot; function is called whenever Devel::MAT::Dumper finds an SV blessed into the given package, and the &quot;dumpmagic&quot; function is called whenever Devel::MAT::Dumper finds an SV with extension magic matching the given magic virtual table pointer. These functions may then inspect the module's state from the SV or MAGIC pointers, and invoke the &quot;DMD_ANNOTATE_SV&quot; macro to provide extra annotations into the heap dump file about how this SV is related to another one.</p>
<p>The &quot;WANT_DMD_API_044&quot; macro is required before &quot;#include&quot;ing the file, so as to enable the API structure described here. Without that, an earlier version of the module is provided instead, which will eventually be removed in some later version.</p>
<p>Under this code structure, a module will cleanly build, install and run just fine if Devel::MAT::Dumper::Helper is not available at build time, so it is not necessary to list that as a &quot;configure_requires&quot; or &quot;build_requires&quot; requirement.</p>
<p>Additionally, the way the inserted code is structured does not cause the XS module to load &quot;Devel::MAT::Dumper&quot; itself, so there is no runtime dependency either, even if the support was made available. The newly inserted code is only invoked if both &quot;Devel::MAT::Dumper&quot; and this XS module are actually loaded.</p>
<p>Note that this entire mechanism is currently experimental.</p> <h2>FUNCTIONS</h2> <h3>write_DMD_helper_h</h3>
<pre>   Devel::MAT::Dumper::Helper-&gt;write_DMD_helper_h;
</pre>
<p>Writes the DMD_helper.h file to the current working directory. To cause the compiler to actually find this file, see extra_compiler_flags.</p> <h3>extra_compiler_flags</h3>
<pre>   @flags = Devel::MAT::Dumper::Helper-&gt;extra_compiler_flags;
</pre>
<p>Returns a list of extra flags that the build scripts should add to the compiler invocation. This enables the C compiler to find the <i>DMD_helper.h</i> file, and also defines a symbol &quot;HAVE_DMD_HELPER&quot; which the XS code can then use in &quot;#ifdef&quot; guards:</p>

<pre>   #ifdef HAVE_DMD_HELPER
   ...
   #endif
</pre> <h3>extend_module_build</h3>
<pre>   Devel::MAT::Dumper::Helper-&gt;extend_module_build( $build );
</pre>
<p>A convenient shortcut for performing all the tasks necessary to make a Module::Build-based distribution use the helper.</p> <h2>XS MACROS</h2>
<p>The header file provides the following macros, which may be used by the XS module.</p> <h3>DMD_SET_PACKAGE_HELPER</h3>
<pre>   typedef int DMD_Helper(pTHX_ DMDContext *ctx, const SV *sv);
   DMD_SET_PACKAGE_HELPER(char *packagename, DMD_Helper *helper);
</pre>
<p>This macro should be called from the &quot;BOOT&quot; section of the XS module to associate a helper function with a named package. Whenever an instance of an object blessed into that package is encountered by the dumper, the helper function will be called to provide extra information about it.</p>
<p>When invoked, the helper function is passed a pointer to the blessed SV directly - remember this will be the underlying object storage and not the &quot;RV&quot; that the Perl code uses to refer to it. It should return an integer that is the sum total of the return values of all the calls to &quot;DMD_ANNOTATE_SV&quot; that it made, or 0 if it did not make any.</p>
<p>The <i>ctx</i> pointer to the helper function points at an opaque structure internal to the &quot;Devel::MAT::Dumper&quot; module. Helper functions are not expected to interact with it, except to pass it on any &quot;DMD_DUMP_STRUCT&quot; calls it may make.</p> <h3>DMD_SET_MAGIC_HELPER</h3>
<pre>   typedef int DMD_MagicHelper(pTHX_ DMDContext *ctx, const SV *sv, MAGIC *mg);
   DMD_SET_MAGIC_HELPER(MGVTBL *vtbl, DMD_MagicHelper *helper);
</pre>
<p>This macro should be called from the &quot;BOOT&quot; section of the XS module to associate a helper function with a given magic virtual method table. Whenever an SV with that kind of magic is encountered by the dumper, the helper function will be called to provide extra information about it.</p>
<p>When invoked, the helper function is passed a pointer to the magical SV as well as the specific &quot;MAGIC&quot; instance responsible for this call. It should return an integer that is the sum total of the return values of all the calls to &quot;DMD_ANNOTATE_SV&quot; that it made, or 0 if it did not make any.</p>
<p>The <i>ctx</i> pointer to the helper function points at an opaque structure internal to the &quot;Devel::MAT::Dumper&quot; module. Helper functions are not expected to interact with it, except to pass it on any &quot;DMD_DUMP_STRUCT&quot; calls it may make.</p> <h3>DMD_ADD_ROOT</h3>
<pre>   DMD_ADD_ROOT(SV *sv, const char *name);
</pre>
<p>This macro should be called from the &quot;BOOT&quot; section of the XS module to add another root SV pointer to be added to the root SVs table. This is useful for annotating static SV pointers or other storage that can refer to SVs or memory structures within the module, but which would not be discovered by a normal heap walk.</p>
<p>The <i>name</i> argument is also used as the description string within the &quot;Devel::MAT&quot; UI. It should begin with either a &quot;+&quot; or &quot;-&quot; character to annotate that the root contains a strong or weak reference, respectively.</p> <h3>DMD_ANNOTATE_SV</h3>
<pre>   DMD_ANNOTATE_SV(const SV *referrer, const SV *referrant, const char *label);
</pre>
<p>This macro should be called by a helper function, in order to provide extra information about the SV it has encountered. The macro notes that a pointer exists from the SV given by <i>referrer</i>, pointing at the SV given by <i>referrant</i>, described by the given string label.</p>
<p>Each call to this macro returns an integer, which the helper function must accumulate the total of, and return that number to the caller.</p>
<p>Not that it is not necessary that either the referrer nor the referrant actually are the SV that the helper function encountered. Arbitrary annotations between SVs are permitted. Additionally, it is permitted that the SV addresses do not in fact point at Perl SVs, but instead point to arbitarary data structures, which should be written about using &quot;DMD_DUMP_STRUCT&quot;.</p> <h3>DMD_DUMP_STRUCT</h3>
<pre>   typedef struct {
     const char *name;
     enum {
       DMD_FIELD_PTR,
       DMD_FIELD_BOOL,
       DMD_FIELD_U8,
       DMD_FIELD_U32,
       DMD_FIELD_UINT,
     } type;
     void *ptr;  /* for type=PTR */
     bool  b;    /* for type=BOOL */
     long  n;    /* for the remaining numerical types */
   } DMDNamedField;
   DMD_DUMP_STRUCT(DMDContext *ctx, const char *name, void *addr, size_t size,
      size_t nfields, const DMDNamedField fields[]);
</pre>
<p>This macro should be called by a helper function, in order to provide extra information about a memory structure that is not a Perl SV. By using this macro, the module can write information into the dumpfile about the memory structure types and values that it operates on, allowing the &quot;Devel::MAT&quot; tooling to operate on it - such as by following pointers and finding or identifying the contents.</p>
<p>The code invoked by this macro at runtime actually does <b>two</b> separate tasks, which are closely related. The first time a call is made for any particular string value in <i>name</i>, the function will write metadata information into the dumpfile which gives the name and type of each of the fields. Every call, including this first one, will write the values of the fields associated with a single instance of the structure, by reusing the information provided to the first call.</p>
<p>The <i>ctx</i> argument must be the value given to the helper function. <i>addr</i> gives the pointer address of the structure itself. <i>size</i> should give its total size in bytes (often sizeof(*ptr) is sufficient here).</p>
<p>The <i>name</i>, <i>nfields</i>, and <i>fields</i> parameters between them are used both by the initial metadata call, and for every structure instance. <i>name</i> gives a unique name to this type of structure - it should be composed of the base name of the XS module, and a local name within the module, separated by &quot;/&quot;. <i>nfields</i> gives the number of individual field instances given in the <i>fields</i> array, which itself provides a label name, a type, and an actual value.</p>
<p>The first two fields of the &quot;DMDNamedField&quot; structure give its name and type, and one subsequent field should be set to give the value for it. Which field to use depends on the type.</p>
<p>Note that it is very important, once a structure name has been seen the first time, that every subsequent call for the same must have exactly the same count of fields, and the types of each of them. The values of the fields, as well as the size of the structure overall, are recorded for every call, but the typing information is stored only once on that first call. It is best to ensure that the module source contains only a single instance of this macro for a given structure name, thus ensuring the type information will always be consistent.</p> <h2>HANDLING C-LEVEL STRUCTURES</h2>
<p>For example, given a C struct definition such as:</p>

<pre>  struct MyData {
    SV *buf;
    int state;
    AV *more_stuff;
  };
</pre>
<p>A call to provide this to the dumpfile could look like:</p>

<pre>  struct MyData *dat = ...;
  DMD_DUMP_STRUCT(ctx, &quot;Module::Name/MyData&quot;, dat, sizeof(struct MyData),
    3, ((const DMDNamedField []){
      {&quot;the buf SV&quot;,        DMD_FIELD_PTR,  .ptr = dat-&gt;buf},
      {&quot;the state&quot;,         DMD_FIELD_UINT, .n   = dat-&gt;state},
      {&quot;the more_stuff AV&quot;, DMD_FIELD_PTR,  .ptr = dat-&gt;more_stuff},
    })
  );
</pre>
<p>Conventionally, names of unique fields all begin &quot;the ...&quot;. Fields that point to other Perl SVs should explain what kind of SV they point to, so any discrepencies can be observed in the tooling later on.</p>
<p>A call to this macro alone is likely not enough to fully link the information in the dumpfile, however. It is unlikely that any pointer value that the dumper itself will encounter would point to this data structure - if so, Perl would not know how to deal with it. It's likely that the module would use some technique such as storing a pointer in the UV field of a blessed SCALAR SV, as a way to retain it. In that typical example, a helper function should be attached to the package name that SV would be blessed into. When the dumper encounters that blessed SV it will invoke the helper function, which can then call &quot;DMD_DUMP_STRUCT&quot; and also use &quot;DMD_ANNOTATE_SV&quot; to provide a linkage between the blessed SV containing the UV value, and this structure.</p>

<pre>  static int dumppackage_mydata(pTHX_ DMDContext *ctx, const SV *sv)
  {
    int ret = 0;
    struct MyData *dat = NUM2PTR(struct MyData *, SvUV((SV *)sv));
    DMD_DUMP_STRUCT(...);
    ret += DMD_ANNOTATE_SV(sv, (SV *)dat, &quot;the MyData structure&quot;);
    return ret;
  }
  BOOT:
</pre>
<p>There is no ordering requirement between these two - the annotation linking the pointers can be made before, or after, the structure itself has been written. In fact, there are no ordering constraints at all; feel free to write the data structures and annotations in whatever order is most natural to the dumper code,</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
