---
title: "PDL::API(3)"
name: "pdl-api"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-api/"
description: "PDL::API – making ndarrays from Perl and C/XS code"
---

<p>PDL::API – making ndarrays from Perl and C/XS code</p> <h2>SYNOPSIS</h2>
<pre><code>  use PDL;
  sub mkmyndarray {
   ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>A simple cookbook how to create ndarrays manually. It covers both the Perl and the C/XS level. Additionally, it describes the PDL core routines that can be accessed from other modules. These routines basically define the PDL API. If you need to access ndarrays from C/XS you probably need to know about these functions.</p>
<p>Also described is the new (as of PDL 2.058) access to PDL operations via C functions, which the XS functions now call.</p> <h3>Creating an ndarray manually from Perl</h3>
<p>Sometimes you want to create an ndarray <i>manually</i> from binary data. You can do that at the Perl level. Examples in the distribution include some of the IO routines. The code snippet below illustrates the required steps.</p>

<pre>   use Carp;
   sub mkmyndarray {
     my $class = shift;
     my $pdl  = $class-&gt;new;
     $pdl-&gt;set_datatype($PDL_B);
     $pdl-&gt;setdims([1,3,4]);
     my $dref = $pdl-&gt;get_dataref();
     # read data directly from file
     open my $file, '&lt;data.dat' or die &quot;couldn't open data.dat&quot;;
     my $len = $pdl-&gt;nelems*PDL::Core::howbig($pdl-&gt;get_datatype);
     croak &quot;couldn't read enough data&quot; if
       read( $file, $$dref, $len) != $len;
     close $file;
     $pdl-&gt;upd_data();
     return $pdl;
   }
</pre> <h3>Creating an ndarray in C</h3>
<p>The following example creates an ndarray at the C level. We use the &quot;Inline&quot; module which is a good way to interface Perl and C, using the &quot;with&quot; capability in Inline 0.68+.</p>
<p>Note that to create a &quot;scalar&quot; ndarray (with no dimensions at all, and a single element), just pass a zero-length &quot;dims&quot; array, with &quot;ndims&quot; as zero.</p>

<pre>   use PDL::LiteF;
   $x = myfloatseq(); # exercise our C ndarray constructor
   print $x-&gt;info,&quot;\n&quot;;
   use Inline with =&gt; 'PDL';
   use Inline C;
   Inline-&gt;init; # useful if you want to be able to 'do'-load this script
   __DATA__
   __C__
   static pdl* new_pdl(int datatype, PDL_Indx dims[], int ndims)
   {
     pdl *p = PDL-&gt;pdlnew();
     if (!p) return p;
     pdl_error err = PDL-&gt;setdims(p, dims, ndims);  /* set dims */
     if (err.error) { PDL-&gt;destroy(p); return NULL; }
     p-&gt;datatype = datatype;         /* and data type */
     err = PDL-&gt;allocdata (p);       /* allocate the data chunk */
     if (err.error) { PDL-&gt;destroy(p); return NULL; }
     return p;
   }
   pdl* myfloatseq()
   {
     PDL_Indx dims[] = {5,5,5};
     pdl *p = new_pdl(PDL_F,dims,3);
     if (!p) return p;
     PDL_Float *dataf = (PDL_Float *) p-&gt;data;
     PDL_Indx i; /* dimensions might be 64bits */
     for (i=0;i&lt;5*5*5;i++)
       dataf[i] = i; /* the data must be initialized ! */
     return p;
   }
</pre> <h3>Wrapping your own data into an ndarray</h3>
<p>Sometimes you obtain a chunk of data from another source, for example an image processing library, etc. All you want to do in that case is wrap your data into an ndarray struct at the C level. Examples using this approach can be found in the IO modules (where FastRaw and FlexRaw use it for mmapped access) and the Gimp Perl module (that uses it to wrap Gimp pixel regions into ndarrays). The following script demonstrates a simple example:</p>

<pre>   use PDL::LiteF;
   use PDL::Core::Dev;
   $y = mkndarray();
   print $y-&gt;info,&quot;\n&quot;;
   imag1 $y;
   use Inline with =&gt; 'PDL';
   use Inline C;
   Inline-&gt;init;
   __DATA__
   __C__
   /* wrap a user supplied chunk of data into an ndarray
    * You must specify the dimensions (dims,ndims) and
    * the datatype (constants for the datatypes are declared
    * in pdl.h; e.g. PDL_B for byte type, etc)
    *
    * when the created ndarray 'p' is destroyed on the
    * Perl side the function passed as the 'delete_magic'
    * parameter will be called with the pointer to the pdl structure
    * and the 'delparam' argument.
    * This gives you an opportunity to perform any clean up
    * that is necessary. For example, you might have to
    * explicitly call a function to free the resources
    * associated with your data pointer.
    * At the very least 'delete_magic' should zero the ndarray's data pointer:
    *
    *     void delete_mydata(pdl* pdl, int param)
    *     {
    *       pdl-&gt;data = 0;
    *     }
    *     pdl *p = pdl_wrap(mydata, PDL_B, dims, ndims, delete_mydata,0);
    *
    * pdl_wrap returns the pointer to the pdl
    * that was created.
    */
   typedef void (*DelMagic)(pdl *, int param);
   static void default_magic(pdl *p, int pa) { p-&gt;data = 0; }
   static pdl* pdl_wrap(void *data, int datatype, PDL_Indx dims[],
                        int ndims, DelMagic delete_magic, int delparam)
   {
     pdl* p = PDL-&gt;pdlnew(); /* get the empty container */
     if (!p) return p;
     pdl_error err = PDL-&gt;setdims(p, dims, ndims);  /* set dims */
     if (err.error) { PDL-&gt;destroy(p); return NULL; }
     p-&gt;datatype = datatype;     /* and data type */
     p-&gt;data = data;             /* point it to your data */
     /* make sure the core doesn't meddle with your data */
     p-&gt;state |= PDL_DONTTOUCHDATA | PDL_ALLOCATED;
     if (delete_magic != NULL)
       PDL-&gt;add_deletedata_magic(p, delete_magic, delparam);
     else
       PDL-&gt;add_deletedata_magic(p, default_magic, 0);
     return p;
   }
   #define SZ 256
   /* a really silly function that makes a ramp image
    * in reality this could be an opaque function
    * in some library that you are using
    */
   static PDL_Byte* mkramp(void)
   {
     PDL_Byte *data;
     int i; /* should use PDL_Indx to support 64bit pdl indexing */
     if ((data = malloc(SZ*SZ*sizeof(PDL_Byte))) == NULL)
       croak(&quot;mkramp: Couldn't allocate memory&quot;);
     for (i=0;i&lt;SZ*SZ;i++)
       data[i] = i % SZ;
     return data;
   }
   /* this function takes care of the required clean-up */
   static void delete_myramp(pdl* p, int param)
   {
     if (p-&gt;data)
       free(p-&gt;data);
     p-&gt;data = 0;
   }
   pdl* mkndarray()
   {
     PDL_Indx dims[] = {SZ,SZ};
     pdl *p;
     p = pdl_wrap((void *) mkramp(), PDL_B, dims, 2,
                  delete_myramp,0); /* the delparam is abitrarily set to 0 */
     return p;
   }
</pre> <h2>IMPLEMENTATION DETAILS</h2> <h3>The Core struct -- getting at PDL core routines at runtime</h3>
<p>PDL uses a technique similar to that employed by the Tk modules to let other modules use its core routines. A pointer to all shared core PDL routines is stored in the $PDL::SHARE variable. XS code should get hold of this pointer at boot time so that the rest of the C/XS code can then use that pointer for access at run time. This initial loading of the pointer is most easily achieved using the functions &quot;PDL_AUTO_INCLUDE&quot; and &quot;PDL_BOOT&quot; that are defined and exported by &quot;PDL::Core::Dev&quot;. Typical usage with the Inline module has already been demonstrated:</p>

<pre>   use Inline with =&gt; 'PDL';
</pre>
<p>In earlier versions of &quot;Inline&quot;, this was achieved like this:</p>

<pre>   use Inline C =&gt; Config =&gt;
     INC           =&gt; &amp;PDL_INCLUDE,
     TYPEMAPS      =&gt; &amp;PDL_TYPEMAP,
     AUTO_INCLUDE  =&gt; &amp;PDL_AUTO_INCLUDE, # declarations
     BOOT          =&gt; &amp;PDL_BOOT;         # code for the XS boot section
</pre>
<p>The code returned by &quot;PDL_AUTO_INCLUDE&quot; makes sure that <i>pdlcore.h</i> is included and declares the static variables to hold the pointer to the &quot;Core&quot; struct. It looks something like this:</p>

<pre>   print PDL_AUTO_INCLUDE;
 #include &lt;pdlcore.h&gt;
 static Core* PDL; /* Structure holds core C functions */
</pre>
<p>The code returned by &quot;PDL_BOOT&quot; retrieves the $PDL::SHARE variable and initializes the pointer to the &quot;Core&quot; struct. For those who know their way around the Perl API here is the code:</p>

<pre>   perl_require_pv (&quot;PDL/Core.pm&quot;); /* make sure PDL::Core is loaded */
#ifndef aTHX_
#define aTHX_
#endif
   if (SvTRUE (ERRSV)) Perl_croak(aTHX_ &quot;%s&quot;,SvPV_nolen (ERRSV));
   SV* CoreSV = perl_get_sv(&quot;PDL::SHARE&quot;,FALSE); /* var with core structure */
   if (!CoreSV)
     Perl_croak(aTHX_ &quot;We require the PDL::Core module, which was not found&quot;);
   if (!(PDL = INT2PTR(Core*,SvIV( CoreSV )))) /* Core* value */
     Perl_croak(aTHX_ &quot;Got NULL pointer for PDL&quot;);
   if (PDL-&gt;Version != PDL_CORE_VERSION)
     Perl_croak(aTHX_ &quot;[PDL-&gt;Version: \%d PDL_CORE_VERSION: \%d XS_VERSION: \%s] The code needs to be recompiled against the newly installed PDL&quot;, PDL-&gt;Version, PDL_CORE_VERSION, XS_VERSION);
</pre>
<p>The &quot;Core&quot; struct contains version info to ensure that the structure defined in <i>pdlcore.h</i> really corresponds to the one obtained at runtime. The code above tests for this</p>

<pre>   if (PDL-&gt;Version != PDL_CORE_VERSION)
     ....
</pre>
<p>For more information on the Core struct see PDL::Internals.</p>
<p>With these preparations your code can now access the core routines as already shown in some of the examples above, e.g.</p>

<pre>  pdl *p = PDL-&gt;pdlnew();
</pre>
<p>By default the C variable named &quot;PDL&quot; is used to hold the pointer to the &quot;Core&quot; struct. If that is (for whichever reason) a problem you can explicitly specify a name for the variable with the &quot;PDL_AUTO_INCLUDE&quot; and the &quot;PDL_BOOT&quot; routines:</p>

<pre>   use Inline C =&gt; Config =&gt;
     INC           =&gt; &amp;PDL_INCLUDE,
     TYPEMAPS      =&gt; &amp;PDL_TYPEMAP,
     AUTO_INCLUDE  =&gt; &amp;PDL_AUTO_INCLUDE 'PDL_Corep',
     BOOT          =&gt; &amp;PDL_BOOT 'PDL_Corep';
</pre>
<p>Make sure you use the same identifier with &quot;PDL_AUTO_INCLUDE&quot; and &quot;PDL_BOOT&quot; and use that same identifier in your own code. E.g., continuing from the example above:</p>

<pre>  pdl *p = PDL_Corep-&gt;pdlnew();
</pre> <h3>Some selected core routines explained</h3>
<p>The full definition of the &quot;Core&quot; struct can be found in the file <i>pdlcore.h</i>. In the following the most frequently used member functions of this struct are briefly explained.</p>
<ul> <li>&quot;pdl *SvPDLV(SV *sv)&quot;</li> <li>&quot;pdl *SetSV_PDL(SV *sv, pdl *it)&quot;</li> <li>&quot;pdl *pdlnew()&quot; <p>&quot;pdlnew&quot; returns an empty pdl object that is initialised like a &quot;null&quot; but with no data. Example:</p>  <pre>  pdl *p = PDL-&gt;pdlnew();
  if (!p) return p;
  pdl_error err = PDL-&gt;setdims(p, dims, ndims);  /* set dims */
  if (err.error) { PDL-&gt;destroy(p); return NULL; }
  p-&gt;datatype = PDL_B;
    </pre> <p>Returns &quot;NULL&quot; if a problem occurred, so check for that.</p> </li> <li>&quot;pdl *null()&quot; <p>Returns &quot;NULL&quot; if a problem occurred, so check for that.</p> </li> <li>&quot;SV *copy(pdl* p, char* )&quot;</li> <li>&quot;void *smalloc(STRLEN nbytes)&quot;</li> <li>&quot;int howbig(int pdl_datatype)&quot;</li> <li>&quot;pdl_error add_deletedata_magic(pdl *p, void (*func)(pdl*, int), int param)&quot;</li> <li>&quot;pdl_error allocdata(pdl *p)&quot;</li> <li>&quot;pdl_error make_physical(pdl *p)&quot;</li> <li>&quot;pdl_error make_physdims(pdl *p)&quot;</li> <li>&quot;pdl_error make_physvaffine(pdl *p)&quot;</li> <li>&quot;void pdl_barf(const char* pat,...)&quot; and &quot;void pdl_warn(const char* pat,...)&quot; <p>These are C-code equivalents of &quot;barf&quot; and &quot;warn&quot;. They include special handling of error or warning messages during pthreading (i.e. processor multi-threading) that defer the messages until after pthreading is completed. When pthreading is complete, perl's &quot;barf&quot; or &quot;warn&quot; is called with the deferred messages. This is needed to keep from calling perl's &quot;barf&quot; or &quot;warn&quot; during pthreading, which can cause segfaults.</p> <p>Note that &quot;barf&quot; and &quot;warn&quot; have been redefined (using c-preprocessor macros) in pdlcore.h to &quot;PDL-&gt;barf&quot; and &quot;PDL-&gt;warn&quot;. This is to keep any XS or PP code from calling perl's &quot;barf&quot; or &quot;warn&quot; directly, which can cause segfaults during pthreading.</p> <p>See PDL::ParallelCPU for more information on pthreading.</p> <p><b>NB</b> As of 2.064, it is <b>highly recommended</b> that you do not call &quot;barf&quot; at all in PP code, but instead use $CROAK(). This will return a &quot;pdl_error&quot; which will transparently be used to throw the correct exception in Perl code, but can be handled suitably by non-Perl callers.</p> </li> <li>   <pre>  converttype
    </pre> <p>Used by &quot;set_datatype&quot; to change an ndarray's type, converting and possibly re-allocating the data if a different size. If the ndarray's &quot;badflag&quot; was set, its &quot;badvalue&quot; will become the default for the new type. Bad values will still be bad. As of 2.093, will physicalise its ndarray.</p> </li> <li>   <pre>  converttypei_new
    </pre> <p>Affine transformation used only by &quot;get_convertedpdl&quot; to convert an ndarray's type. Not bad-value aware.</p> </li> <li>   <pre>  get_convertedpdl
    </pre> <p>Used by &quot;convert&quot; in PDL::Core.</p> </li> <li>   <pre>  affine_new
    </pre> <p>Creates a child vaffine ndarray from given parent ndarray, with given offs (starting point for that pthread in that ndarray), inclist and dims.</p> </li> <li>   <pre>  make_trans_mutual
    </pre> <p>Triggers the actual running of a previously-set-up &quot;pdl_trans&quot;.</p> </li> <li>   <pre>  get
    </pre> <p>Get data at given coordinates.</p> </li> <li>   <pre>  get_offs
    </pre> <p>Get data at given offset.</p> </li> <li>   <pre>  put_offs
    </pre> <p>Put data at given offset.</p> </li> <li>   <pre>  setdims_careful
    </pre> <p>Despite the name, just calls &quot;resize_defaultincs&quot; then &quot;reallocbroadcastids&quot; with one.</p> </li> <li>   <pre>  destroy
    </pre> <p>Destroy ndarray.</p> </li> <li>   <pre>  reallocdims
    </pre> <p>Cause the ndarray to have given number of dimensions, destroying previous ones.</p> </li> <li>   <pre>  reallocbroadcastids
    </pre> <p>Reallocate n broadcastids. Set the new extra ones to the end.</p> </li> <li>   <pre>  resize_defaultincs
    </pre> <p>Recalculate default increments from &quot;dims&quot;, and grow the PDL data.</p> </li>
</ul> <h3>Handy macros from pdl.h</h3>
<p>Some of the C API functions return &quot;PDL_Anyval&quot; C type which is a structure and therefore requires special handling.</p>
<p>You might want to use for example &quot;get_pdl_badvalue&quot; function:</p>

<pre> /* THIS DOES NOT WORK! (although it did in older PDL) */
 if( PDL-&gt;get_pdl_badvalue(a) == 0 )  { ... }
 /* THIS IS CORRECT */
 double bad_a;
 PDL_Anyval bv = PDL-&gt;get_pdl_badvalue(a);
 if (bv.type &lt; 0) croak(&quot;error getting badvalue&quot;);
 ANYVAL_TO_CTYPE(bad_a, double, bv);
 if( bad_a == 0 ) { ... }
</pre>
<p>As of PDL 2.014, in <i>pdl.h</i> there are the following macros for handling PDL_Anyval from C code:</p>

<pre> ANYVAL_FROM_CTYPE(out_anyval, out_anyval_type, in_variable)
 ANYVAL_TO_CTYPE(out_variable, out_ctype, in_anyval)
 ANYVAL_EQ_ANYVAL(x, y) /* returns -1 on type error */
</pre>
<p>As of PDL 2.039 (returns -1 rather than croaking on failure as of 2.064) there is:</p>

<pre> ANYVAL_ISNAN(anyval)
</pre>
<p>As of PDL 2.040 (changed parameter list, also returns -1 rather than croaking on failure, in 2.064) - you need to check the badflag first:</p>

<pre> ANYVAL_ISBAD(in_anyval, badval)
</pre>
<p>e.g.</p>

<pre> int badflag = (x-&gt;state &amp; PDL_BADVAL) &gt; 0;
 PDL_Anyval badval = pdl_get_pdl_badvalue(x);
 if (badflag) {
   int isbad = ANYVAL_ISBAD(result, badval);
   if (isbad == -1) croak(&quot;ANYVAL_ISBAD error on types %d, %d&quot;, result.type, badval.type);
   if (isbad)
     RETVAL = newSVpvn( &quot;BAD&quot;, 3 );
   else
     ANYVAL_TO_SV(RETVAL, result);
 } else
   ANYVAL_TO_SV(RETVAL, result);
</pre>
<p>As of PDL 2.058, there are:</p>

<pre>  ANYVAL_FROM_CTYPE_OFFSET(result, datatype, x, ioff);
  ANYVAL_TO_CTYPE_OFFSET(x, ioff, datatype, value);
</pre>
<p>The latter dispatches on both the destination type and the input &quot;anyval&quot; type. They are intended for retrieving values from, and setting them within, ndarrays.</p>
<p>As of PDL 2.048, in <i>pdlperl.h</i> there are:</p>

<pre> ANYVAL_FROM_SV(out_anyval, in_SV, use_undefval, forced_type, warn_undef)
 ANYVAL_TO_SV(out_SV, in_anyval)
</pre>
<p>Because these are used in the PDL <i>typemap</i>, you will need to include <i>pdlperl.h</i> in any XS file with functions that take or return a &quot;PDL_Anyval&quot;.</p>
<p>As of 2.083, &quot;ANYVAL_TO_SV&quot; assigns a value into the passed &quot;SV*&quot; using the Perl API, rather than assigning the given C value to having a newly-created &quot;SV*&quot;, so the caller is responsible for memory-management.</p>
<p><i>PDL_GENERICSWITCH et al</i></p>
<p>As of 2.058, there is a mechanism to use pure C macros (without Perl generation) to do PDL type-generic operations, using the X macro &lt;https://en.wikipedia.org/wiki/X_macro&gt; concept. A simple(ish) example, that extracts the right &quot;struct&quot; member based on an ndarray's &quot;type&quot; variable (from &quot;badvalue&quot; in PDL::Bad):</p>

<pre>  #define X(datatype, ctype, ppsym, ...) \
      *((ctype *)p-&gt;data) = PDL-&gt;bvals.ppsym;
      PDL_GENERICSWITCH(PDL_TYPELIST_ALL, type, X, croak(&quot;Not a known data type code=%d&quot;, type))
  #undef X
</pre>
<p>An example using a mapping from one ndarray type to another, with an outer and inner type, from the same function:</p>

<pre>  #define X_OUTER(datatype, ctype, ppsym, ...) \
        ctype cnewval = val.value.ppsym;
  #define X_INNER(datatype, ctype, ppsym, ...) \
        PDL-&gt;bvals.ppsym = cnewval;
        PDL_GENERICSWITCH2(
          PDL_TYPELIST_ALL, val.type, X_OUTER, croak(&quot;Not a known data type code=%d&quot;, val.type),
          PDL_TYPELIST_ALL_, type, X_INNER, croak(&quot;Not a known data type code=%d&quot;, type))
  #undef X_OUTER
  #undef X_INNER
</pre>
<p>You will note the above examples simply hardcode external variable names, e.g. &quot;cnewval&quot;, which they can afford to do as they are very local. In lambda calculus terms, those variables are not bound by the C macros.</p>
<p>Next is an example that <i>does</i> such lambda binding, adding &quot;outany, inval,&quot; after the mandatory arguments to &quot;PDL_GENERICSWITCH&quot;. The additional comma after &quot;inval&quot; is absolutely needed, so that when the arguments are expanded at the start of arguments to the &quot;X macro&quot; (here, &quot;ANYVAL_FROM_CTYPE_X&quot;), it's syntactically valid:</p>

<pre>  #define ANYVAL_FROM_CTYPE_X(outany, inval, datatype, ctype, ppsym, ...) \
    (outany).type = datatype; (outany).value.ppsym = (inval);
  #define ANYVAL_FROM_CTYPE(outany,avtype,inval) \
    PDL_GENERICSWITCH(PDL_TYPELIST_ALL, avtype, ANYVAL_FROM_CTYPE_X, \
      outany.type = -1; outany.value.H = 0, \
      outany, inval, \
    )
</pre>
<p>A more complex example, implemented for 2.096, does away with the last Perl code generation for <i>pdlperl.h</i>, and unpacks the &quot;switch&quot; statement to use several &quot;lister macros&quot;:</p>

<pre>  #define ANYVAL_UNSIGNED_X(outsv, inany, sym, ctype, ppsym, ...) \
    sv_setuv(outsv, (UV)(inany.value.ppsym));
  #define ANYVAL_SIGNED_X(outsv, inany, sym, ctype, ppsym, ...) \
    sv_setiv(outsv, (IV)(inany.value.ppsym));
  #define ANYVAL_FLOATREAL_X(outsv, inany, sym, ctype, ppsym, ...) \
    sv_setnv(outsv, (NV)(inany.value.ppsym));
  #define ANYVAL_COMPLEX_X(outsv, inany, sym, ctype, ppsym, shortctype, defbval, realctype, convertfunc, floatsuffix, ...) \
    PDL_MAKE_PERL_COMPLEX(outsv, creal ## floatsuffix(inany.value.ppsym), cimag ## floatsuffix(inany.value.ppsym));
  #define ANYVAL_TO_SV(outsv,inany) do { switch (inany.type) { \
    PDL_TYPELIST_UNSIGNED(PDL_GENERICSWITCH_CASE, ANYVAL_UNSIGNED_X, (outsv,inany,),) \
    PDL_TYPELIST_SIGNED(PDL_GENERICSWITCH_CASE, ANYVAL_SIGNED_X, (outsv,inany,),) \
    PDL_TYPELIST_FLOATREAL(PDL_GENERICSWITCH_CASE, ANYVAL_FLOATREAL_X, (outsv,inany,),) \
    PDL_TYPELIST_COMPLEX(PDL_GENERICSWITCH_CASE, ANYVAL_COMPLEX_X, (outsv,inany,),) \
    default: outsv = &amp;PL_sv_undef; \
    } \
   } while (0)
</pre>
<p>Points this author is noting while he still understands them (these macros are somewhat fiendish), having revisited them some months after creating this lambda-binding capability:</p>
<ul> <li>as with the last example, the &quot;X macro&quot; gets additional arguments at the start;</li> <li>the &quot;PDL_GENERICSWITCH_CASE&quot; macro needs those wrapped in parentheses so the C preprocessor will treat them as one thing (the &quot;PDL_GENERICSWITCH&quot; system does this for you);</li> <li>passing those on needs the additional &quot;,&quot; at the end of that parenthesised group so that when it is prepended to the expansion of arguments in the no-extra-arguments case, chaos does not ensue.</li>
</ul> <h3>Access to PDL operations as C functions</h3>
<p>As of 2.058, all PDL operations can be accessed from C code in a similar way to XS functions, since that is what the XS functions now call. Each module defines various C functions and data-structures for each operation, as needed to operate as a PDL transformation. The entry point from outside (and from XS functions) is a C function called &quot;pdl_(operationname)_run&quot;, with a signature derived from its &quot;Pars&quot; and &quot;OtherPars&quot;. E.g.</p>

<pre>  # from PDL::Primitive
  pp_def('wtstat',
    Pars =&gt; 'a(n); wt(n); avg(); [o]b();',
    OtherPars =&gt; 'int deg',
    # ...
  );
</pre>
<p>has the C signature:</p>

<pre>  void pdl_run_wtstat(pdl *a, pdl *wt, pdl *avg, pdl *b, int deg);
</pre>
<p>Not very surprisingly, all &quot;pdl*&quot; parameters must be initialised (at least to &quot;PDL-&gt;null&quot; status), and they are changed according to the operation's specification. This makes the XS &quot;_(name)_int&quot; non-varargs XS functions very thin layers over this.</p> <h2>SEE ALSO</h2>
<p>PDL</p>
<p>Inline</p> <h2>BUGS</h2>
<p>This manpage is still under development. Feedback and corrections are welcome.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013 Chris Marshall (chm@cpan.org).</p>
<p>Copyright 2010 Christian Soeller (c.soeller@auckland.ac.nz). You can distribute and/or modify this document under the same terms as the current Perl license.</p>
<p>See: http://dev.perl.org/licenses/</p>
