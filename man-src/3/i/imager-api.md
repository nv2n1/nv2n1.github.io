---
title: "Imager::API(3)"
name: "imager-api"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-api/"
description: "Imager::API – Imager's C API - introduction."
---

<p>Imager::API – Imager's C API - introduction.</p> <h2>SYNOPSIS</h2>
<pre><code>  #include "imext.h"
  #include "imperl.h"
  DEFINE_IMAGER_CALLBACKS;
  MODULE = Your::Module  PACKAGE = Your::Module
  ...
  BOOT:
    /* any release with the API */
    PERL_INITIALIZE_IMAGER_CALLBACKS;
    /* preferred from Imager 0.91 */
    PERL_INITIALIZE_IMAGER_CALLBACKS_NAME("My::Module");</code></pre><h2>DESCRIPTION</h2>
<p>The API allows you to access Imager functions at the C level from XS and from &quot;Inline::C&quot;.</p>
<p>The intent is to allow users to:</p>
<ul> <li>write C code that does Imager operations the user might do from Perl, but faster, for example, the Imager::CountColor example.</li> <li>write C code that implements an application specific version of some core Imager object, for example, Imager::SDL.</li> <li>write C code that hooks into Imager's existing methods, such as filter or file format handlers.</li>
</ul>
<p>See Imager::Inline for information on using Imager's Inline::C support.</p> <h2>Beware</h2>
<dl> 
<dt>•</dt> 
<dd>don't return an object you received as a parameter - this will cause the object to be freed twice.</dd>
</dl> <h2>Types</h2>
<p>The API makes the following types visible:</p>
<ul> <li>&quot;i_img&quot; - used to represent an image</li> <li>&quot;i_color&quot; - used to represent a color with up to 8 bits per sample.</li> <li>&quot;i_fcolor&quot; - used to represent a color with a double per sample.</li> <li>&quot;i_fill_t&quot; - fill objects&gt;&gt; - an abstract fill</li> <li>&quot;im_context_t&quot; - Imager's per-thread state.</li>
</ul>
<p>At this point there is no consolidated font object type, and hence the font functions are not visible through Imager's API.</p> <h3>i_img</h3>
<p>This contains the dimensions of the image (&quot;xsize&quot;, &quot;ysize&quot;, &quot;channels&quot;), image metadata (&quot;ch_mask&quot;, &quot;bits&quot;, &quot;type&quot;, &quot;virtual&quot;), potentially image data (&quot;idata&quot;) and a function table, with pointers to functions to perform various low level image operations.</p>
<p>The only time you should directly write to any value in this type is if you're implementing your own image type.</p>
<p>The typemap includes type names Imager and Imager::ImgRaw as typedefs for &quot;i_img *&quot;.</p>
<p>For incoming parameters the typemap will accept either Imager or Imager::ImgRaw objects.</p>
<p>For return values the typemap will produce a full Imager object for an Imager return type and a raw image object for an Imager::ImgRaw return type.</p> <h3>i_color</h3>
<p>Represents an 8-bit per sample color. This is a union containing several different structs for access to components of a color:</p>
<ul> <li>&quot;gray&quot; - single member &quot;gray_color&quot;.</li> <li>&quot;rgb&quot; - &quot;r&quot;, &quot;g&quot;, &quot;b&quot; members.</li> <li>&quot;rgba&quot; - &quot;r&quot;, &quot;g&quot;, &quot;b&quot;, &quot;a&quot; members.</li> <li>&quot;channels&quot; - array of channels.</li>
</ul>
<p>Use &quot;Imager::Color&quot; for parameter and return value types.</p> <h3>i_fcolor</h3>
<p>Similar to &quot;i_color&quot; except that each component is a double instead of an unsigned char.</p>
<p>Use Imager::Color::Float for parameter and return value types.</p> <h3>i_fill_t</h3>
<p>Abstract type containing pointers called to perform low level fill operations.</p>
<p>Unless you're defining your own fill objects you should treat this as an opaque type.</p>
<p>Use Imager::FillHandle for parameter and return value types. At the Perl level this is stored in the &quot;fill&quot; member of the Perl level Imager::Fill object.</p> <h3>i_io_glue_t</h3>
<p>&quot;i_io_glue_t&quot; is Imager's I/O abstraction.</p>
<p>Historically named &quot;io_glue&quot;, and this name is available for backward compatibility.</p> <h3>im_context_t</h3>
<p>This new type is an opaque type that stores Imager's per-thread state, including the error message stack, the current log file state and image size file limits.</p>
<p>While Imager's internal typemap provides a &quot;T_PTROBJ&quot; mapping and a DESTROY method for this type you <b>must</b> never return objects of this type back to perl.</p>
<p>See &quot;Context objects&quot; for more information.</p> <h3>i_polygon_t</h3>
<p>Represents a single polygon supplied to <b>i_poly_poly_aa()</b> and <b>i_poly_poly_aa_cfill()</b>.</p>
<p>This is a structure with 3 members:</p>
<ul> <li>&quot;x&quot;, &quot;y&quot; - pointers to the first elements of arrays of doubles that define the vertices of the polygon.</li> <li>&quot;count&quot; - the number of values in each of the &quot;x&quot; and &quot;y&quot; arrays.</li>
</ul> <h3>i_poly_fill_mode_t</h3>
<p>An enumerated type of the possible fill modes for polygons:</p>
<ul> <li>&quot;i_pfm_evenodd&quot; - if areas overlap an odd number of times, they are filled, and are otherwise unfilled.</li> <li>&quot;i_pfm_nonzero&quot; - areas that have an unbalanced clockwise and anti-clockwise boundary are filled. This is the same as &quot;WindingRule&quot; for X and &quot;WINDING&quot; for Win32 GDI.</li>
</ul> <h2>Create an XS module using the Imager API</h2> <h3>&quot;Foo.pm&quot;</h3>
<p>Load Imager:</p>

<pre>  use Imager 0.48;
</pre>
<p>and bootstrap your XS code - see XSLoader or DynaLoader.</p> <h3>&quot;Foo.xs&quot;</h3>
<p>You'll need the following in your XS source:</p>
<ul> <li>include the Imager external API header, and the perl interface header:  <pre>  #include &quot;imext.h&quot;
  #include &quot;imperl.h&quot;
    </pre> </li> <li>create the variables used to hold the callback table:  <pre>  DEFINE_IMAGER_CALLBACKS;
    </pre> </li> <li>initialize the callback table in your &quot;BOOT&quot; code:  <pre>  BOOT:
    PERL_INITIALIZE_IMAGER_CALLBACKS;
    </pre> <p>From Imager 0.91 you can supply your module name to improve error reporting:</p>  <pre>  BOOT:
    PERL_INITIALIZE_IMAGER_CALLBACKS_NAME(&quot;My::Module&quot;);
    </pre> </li>
</ul> <h3>foo.c</h3>
<p>In any other source files where you want to access the Imager API, you'll need to:</p>
<dl> 
<dt>•</dt> 
<dd>include the Imager external API header:  <pre>  #include &quot;imext.h&quot;
    </pre> </dd>
</dl> <h3>&quot;Makefile.PL&quot;</h3>
<p>If you're creating an XS module that depends on Imager's API your &quot;Makefile.PL&quot; will need to do the following:</p>
<ul> <li>&quot;use Imager::ExtUtils;&quot;</li> <li>include Imager's include directory in INC:  <pre>  INC =&gt; Imager::ExtUtils-&gt;includes
    </pre> </li> <li>use Imager's typemap:  <pre>  TYPEMAPS =&gt; [ Imager::ExtUtils-&gt;typemap ]
    </pre> </li> <li>include Imager 0.48 as a PREREQ_PM:  <pre>   PREREQ_PM =&gt;
   {
    Imager =&gt; 0.48,
   },
    </pre> </li> <li>Since you use Imager::ExtUtils in &quot;Makefile.PL&quot; (or &quot;Build.PL&quot;) you should include Imager in your configure_requires:  <pre>   META_MERGE =&gt;
   {
     configure_requires =&gt; { Imager =&gt; &quot;0.48&quot; }
   },
    </pre> </li>
</ul> <h2>Context objects</h2>
<p>Starting with Imager 0.93, Imager keeps some state per-thread rather than storing it in global (or static) variables. The intent is to improve support for multi-threaded perl programs.</p>
<p>For the typical XS or Inline::C module using Imager's API this won't matter - the changes are hidden behind macros and rebuilding your module should require no source code changes.</p>
<p>Some operations will be slightly slower, these include:</p>
<ul> <li>creating an image</li> <li>reporting errors</li> <li>creating I/O objects</li> <li>setting/getting/testing image file limits</li> <li>logging</li>
</ul>
<p>You can avoid this fairly minor overhead by adding a &quot;#define&quot;:</p>

<pre>  #define IMAGER_NO_CONTEXT
</pre>
<p>before including any Imager header files, but you will need to manage context objects yourself.</p>
<p>Some functions and macros that are available without &quot;IMAGER_NO_CONTEXT&quot; are not available with it defined, these are:</p>
<dl> 
<dt>•</dt> 
<dd><b>mm_log()</b> - to avoid using a different context object for the line header and the line text you need to use <b>im_log()</b> instead, with a context object visible in scope.</dd>
</dl> <h3>&quot;aIMCTX&quot;</h3>
<p>With &quot;IMAGER_NO_CONTEXT&quot; defined, &quot;aIMCTX&quot; refers to the locally defined context object, either via one the of the &quot;dIMCTX&quot; macros or as a parameter with the &quot;pIMCTX&quot; macro.</p>
<p>Without &quot;IMAGER_NO_CONTEXT&quot;, &quot;aIMCTX&quot; is a call to im_get_context() which retrieves the context object for the current thread.</p>
<p>There is no &quot;aIMCTX_&quot; macro, any Imager function that can accept a context parameter always accepts it.</p> <h3>&quot;pIMCTX&quot;</h3>
<p>This macro declares a variable of type &quot;im_context_t&quot; that's accessible via the &quot;aIMCTX&quot; macro. This is intended for use as a parameter declaration for functions:</p>

<pre>  void f(pIMCTX) {
    ... use aIMCTX here
  }
  void g(...) {
    ...
    f(aIMCTX);
  }
</pre> <h3>&quot;dIMCTX&quot;</h3>
<p>Defines a local context variable and initializes it via <b>im_get_context()</b>.</p> <h3>&quot;dIMCTXim&quot;</h3>
<p>Defines a local context variable and initializes it from the context stored in an image object, eg:</p>

<pre>  void f(i_img *im) {
    dIMCTXim(im);
    ...
  }
</pre> <h3>&quot;dIMCTXio&quot;</h3>
<p>Defines a local context variable and initializes it from the context stored in an I/O object object.</p>

<pre>  void f(i_io_glue_t *io) {
    dIMCTXio(io);
    ...
  }
</pre> <h3>&quot;dIMCTXctx&quot;</h3>
<p>Defines a local context variable accessible via &quot;aIMCTX&quot; in terms of an expression you supply:</p>

<pre>  void f(my_object *p) {
    dIMCTXctx(p-&gt;context);
    ...
  }
</pre>
<p>This can be used to define your own local context macro:</p>

<pre>  #define dIMCTXmine(mine) ((mine)-&gt;context)
  void f(my_object *p) {
    dIMCTXmine(p);
    ...
  }
</pre> <h2>Mutex Functions</h2>
<p>Since some libraries are not thread safe, Imager's API includes some simple mutex functions.</p>
<p>To create a mutex:</p>

<pre>  i_mutex_t m = i_mutex_new();
</pre>
<p>To control or lock the mutex:</p>

<pre>  i_mutex_lock(m);
</pre>
<p>To release or unlock the mutex:</p>

<pre>  i_mutex_unlock(m);
</pre>
<p>To free any resources used by the mutex:</p>

<pre>  i_mutex_destroy(m);
</pre>
<p>I most cases where you'd use these functions, your code would create the mutex in your BOOT section, then lock and unlock the mutex as needed to control access to the library.</p> <h2>Context slots</h2>
<p>To avoid abstracting the platform TLS and thread clean up handling, Imager provides simple APIs for storing per-context information.</p>
<p>To allocate a slot:</p>

<pre>  im_slot_t slot = im_context_slot_new(callback)
</pre>
<p>where callback is a (possibly NULL) function pointer called when the context object is destroyed.</p>
<p>By default, the stored value for a slot is NULL, whether for a new context or for a cloned context.</p>
<p>To store a value:</p>

<pre>  im_context_slot_set(aIMCTX, slot, somevalue);
</pre>
<p>where &quot;somevalue&quot; can be represented as a &quot;void *&quot;.</p>
<p>To retrieve the value:</p>

<pre>  value = im_context_slot_get(aIMCTX, slot);
</pre> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Imager, Imager::ExtUtils, Imager::APIRef, Imager::Inline</p>
