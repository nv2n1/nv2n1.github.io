---
title: "PDL::Internals(3)"
name: "pdl-internals"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-internals/"
description: "PDL::Internals – description of some aspects of the current internals"
---

<p>PDL::Internals – description of some aspects of the current internals</p> <h2>SYNOPSIS</h2>
<pre><code>  # let PDL tell you what it's doing
  use PDL;
  PDL::Core::set_debugging(1);
  $pa = sequence(6, 3, 2);
  $pb = $pa-&gt;slice('1:3');
  $pc = $pb-&gt;matmult($pb);
  $pd = $pc-&gt;dsumover;
  print "pb=$pb\npc=$pc\npd=$pd";</code></pre><h2>DESCRIPTION</h2> <h3>Intro</h3>
<p>This document explains various aspects of the current implementation of PDL. If you just want to use PDL for something, you definitely do not need to read this. Even if you want to interface your C routines to PDL or create new PDL::PP functions, you do not need to read this man page (though it may be informative). This document is primarily intended for people interested in debugging or changing the internals of PDL. To read this, a good understanding of the C language and programming and data structures in general is required, as well as some Perl understanding. If you read through this document and understand all of it and are able to point what any part of this document refers to in the PDL core sources and additionally struggle to understand PDL::PP, you will be awarded the title &quot;PDL Guru&quot;.</p>
<p><b>Warning:</b> If it seems that this document has got out of date, please inform the PDL porters email list (pdl-devel@lists.sourceforge.net). This may well happen.</p> <h3>ndarrays</h3>
<p>The pdl data object is generally an opaque scalar reference into a pdl structure in memory. Alternatively, it may be a hash reference with the &quot;PDL&quot; field containing the scalar reference (this makes overloading ndarrays easy, see PDL::Objects). You can easily find out at the Perl level which type of ndarray you are dealing with. The example code below demonstrates how to do it:</p>

<pre>   # check if this is an ndarray
   die &quot;not an ndarray&quot; unless UNIVERSAL::isa($pdl, 'PDL');
   # is it a scalar ref or a hash ref?
   if (UNIVERSAL::isa($pdl, &quot;HASH&quot;)) {
     die &quot;not a valid PDL&quot;
       unless exists $pdl-&gt;{PDL} &amp;&amp; UNIVERSAL::isa($pdl-&gt;{PDL},'PDL');
     print &quot;This is a hash reference,&quot;,
       &quot; the PDL field contains the scalar ref\n&quot;;
   } else {
     print &quot;This is a scalar ref that points to address $$pdl in memory\n&quot;;
   }
</pre>
<p>The scalar reference points to the numeric address of a C structure of type &quot;pdl&quot; which is defined in <i>pdl.h</i>. The mapping between the object at the Perl level and the C structure containing the actual data and structural that makes up an ndarray is done by the PDL typemap. The functions used in the PDL typemap are defined pretty much at the top of the file <i>pdlcore.h</i>. So what does the structure look like:</p>

<pre>        struct pdl {
           unsigned long magicno; /* Always stores PDL_MAGICNO as a sanity check */
             /* This is first so most pointer accesses to wrong type are caught */
           int state;        /* What's in this pdl */
           pdl_trans *trans_parent; /* Opaque pointer to internals of transformation from
                                parent */
           pdl_vaffine *vafftrans;
           void*    sv;      /* (optional) pointer back to original sv.
                                  ALWAYS check for non-null before use.
                                  We cannot inc refcnt on this one or we'd
                                  never get destroyed */
           void *datasv;        /* Pointer to SV containing data. Refcnt inced */
           void *data;            /* Null: no data alloced for this one */
           PDL_Indx nvals;           /* How many values allocated */
           int datatype;
           PDL_Indx   *dims;      /* Array of data dimensions */
           PDL_Indx   *dimincs;   /* Array of data default increments */
           short    ndims;     /* Number of data dimensions */
           unsigned char *broadcastids;  /* Starting index of the broadcast index set n */
           unsigned char nbroadcastids;
           pdl_trans *def_trans_children[PDL_NCHILDREN];
           PDL_Indx ntrans_children_allocated;
           PDL_Indx first_trans_child_available;
           struct pdl_trans *trans_children;
           PDL_Indx   def_dims[PDL_NDIMS];   /* Preallocated space for efficiency */
           PDL_Indx   def_dimincs[PDL_NDIMS];   /* Preallocated space for efficiency */
           unsigned char def_broadcastids[PDL_NBROADCASTIDS];
           struct pdl_magic *magic;
           void *hdrsv; /* &quot;header&quot;, settable from outside */
           PDL_Value value; /* to store at least one value */
        };
</pre>
<p>This is quite a structure for just storing some data in - what is going on?</p>
<p><i>Data storage</i></p>
<p>We are going to start with some of the simpler members: first of all, there are the members (as of 2.078)</p>

<pre>        void *datasv;
        PDL_Value value; /* to store at least one value */
</pre>
<p>which are a pointer to a Perl SV structure (&quot;SV *&quot;), and a union value of all possible single PDL values. If the ndarray's whole data will fit in the &quot;value&quot;, the &quot;datasv&quot; will not be used except by &quot;get_dataref&quot; in PDL::Core for temporary use by Perl code. It will then be destroyed by the call to &quot;upd_data&quot; in PDL::Core method unless that is passed a true value to keep the &quot;datasv&quot; around (largely used by the memory-mapping implementation).</p>
<p>Otherwise, the SV is expected to be representing a string, in which the data of the ndarray is stored in a tightly packed form. This pointer counts as a reference to the SV so the reference count has been incremented when the &quot;SV *&quot; was placed here (this reference count business has to do with Perl's garbage collection mechanism -- don't worry if this doesn't mean much to you). This pointer is allowed to have the value &quot;NULL&quot; which means that there is no actual Perl SV for this data, as alluded above. Note the use of an SV* was purely for convenience, it allows easy transformation of packed data from files into ndarrays. Other implementations are not excluded.</p>
<p>The actual pointer to data is stored in the member</p>

<pre>        void *data;
</pre>
<p>which contains a pointer to a memory area with space for</p>

<pre>        PDL_Indx nvals;
</pre>
<p>data items of the data type of this ndarray. PDL_Indx is either 'long' or 'long long' depending on whether your perl is 64bit or not.</p>
<p>The data type of the data is stored in the variable</p>

<pre>        int datatype;
</pre>
<p>the values for this member are given in the enum &quot;pdl_datatypes&quot; (see <i>pdl.h</i>). Currently we have byte, short, unsigned short, long, index (either long or long long), long long, float and double (plus complex equivalents) types, see also PDL::Types.</p>
<p><i>Dimensions</i></p>
<p>The number of dimensions in the ndarray is given by the member</p>

<pre>        int ndims;
</pre>
<p>which shows how many entries there are in the arrays</p>

<pre>        PDL_Indx   *dims;      
        PDL_Indx   *dimincs;
</pre>
<p>These arrays are intimately related: &quot;dims&quot; gives the sizes of the dimensions and &quot;dimincs&quot; is always calculated by the code</p>

<pre>        PDL_Indx inc = 1;
    for(i=0; i&lt;it-&gt;ndims; i++) {
                it-&gt;dimincs[i] = inc; inc *= it-&gt;dims[i];
        }
</pre>
<p>in the routine &quot;pdl_resize_defaultincs&quot; in &quot;pdlapi.c&quot;. What this means is that the dimincs can be used to calculate the offset by code like</p>

<pre>        PDL_Indx offs = 0;
        for(i=0; i&lt;it-&gt;ndims; i++) {
                offs += it-&gt;dimincs[i] * index[i];
        }
</pre>
<p>but this is not always the right thing to do, at least without checking for certain things first.</p>
<p><i>Default storage</i></p>
<p>Since the vast majority of ndarrays don't have more than 6 dimensions, it is more efficient to have default storage for the dimensions and dimincs inside the PDL struct.</p>

<pre>        PDL_Indx   def_dims[PDL_NDIMS];   
        PDL_Indx   def_dimincs[PDL_NDIMS];
</pre>
<p>The &quot;dims&quot; and &quot;dimincs&quot; may be set to point to the beginning of these arrays if &quot;ndims&quot; is smaller than or equal to the compile-time constant &quot;PDL_NDIMS&quot;. This is important to note when freeing an ndarray struct. The same applies for the broadcastids:</p>

<pre>        unsigned char def_broadcastids[PDL_NBROADCASTIDS];
</pre>
<p><i>Magic</i></p>
<p>It is possible to attach magic to ndarrays, much like Perl's own magic mechanism. If the member pointer</p>

<pre>           struct pdl_magic *magic;
</pre>
<p>is nonzero, the PDL has some magic attached to it. The implementation of magic can be gleaned from the file <i>pdlmagic.c</i> in the distribution.</p>
<p><i>State</i></p>
<p>One of the first members of the structure is</p>

<pre>        int state;
</pre>
<p>The possible flags and their meanings are given in &quot;pdl.h&quot;. These are mainly used to implement the lazy evaluation mechanism and keep track of ndarrays in these operations.</p>
<p><i>Transformations and virtual affine transformations</i></p>
<p>As you should already know, ndarrays often carry information about where they come from. For example, the code</p>

<pre>        $y = $x-&gt;slice(&quot;2:5&quot;);
        $y .= 1;
</pre>
<p>will alter $x. So $y and $x <i>know</i> that they are connected via a &quot;slice&quot;-transformation. This information is stored in the members</p>

<pre>        pdl_trans *trans_parent;
        pdl_vaffine *vafftrans;
</pre>
<p>Both $x (the <i>parent</i>) and $y (the child) store this information about the transformation in appropriate slots of the &quot;pdl&quot; structure.</p>
<p>&quot;pdl_trans&quot; and &quot;pdl_vaffine&quot; are structures that we will look at in more detail below.</p>
<p><i>The Perl SVs</i></p>
<p>When ndarrays are referred to through Perl SVs, we store an additional reference to it in the member</p>

<pre>        void*    sv;
</pre>
<p>in order to be able to return a reference to the user when they want to inspect the transformation structure on the Perl side.</p>
<p>Also, we store an opaque</p>

<pre>        void *hdrsv;
</pre>
<p>which is just for use by the user to hook up arbitrary data with this sv. This one is generally manipulated through sethdr and gethdr calls.</p> <h3>Smart references and transformations: slicing and dicing</h3>
<p>Smart references and most other fundamental functions operating on ndarrays are implemented via <i>transformations</i> (as mentioned above) which are represented by the type &quot;pdl_trans&quot; in PDL.</p>
<p>A transformation links input and output ndarrays and contains all the infrastructure that defines how:</p>
<ul> <li>output ndarrays are obtained from input ndarrays;</li> <li>changes in smart-linked output ndarrays (e.g. the <i>child</i> of a sliced <i>parent</i> ndarray) are flowed back to the input ndarray in transformations where this is supported (the most often used example being &quot;slice&quot; here);</li> <li>datatype and size of output ndarrays that need to be created are obtained.</li>
</ul>
<p>In general, executing a PDL function on a group of ndarrays results in creation of a transformation of the requested type that links all input and output arguments (at least those that are ndarrays). In PDL functions that support data flow between input and output args (e.g. &quot;slice&quot;, &quot;index&quot;) this transformation links <i>parent</i> (input) and <i>child</i> (output) ndarrays permanently until either the link is explicitly broken by user request (&quot;sever&quot; at the Perl level) or all parents and children have been destroyed. In those cases the transformation is lazy-evaluated, e.g. only executed when ndarray values are actually accessed.</p>
<p>In <i>non-flowing</i> functions, for example addition (&quot;+&quot;) and inner products (&quot;inner&quot;), the transformation is installed just as in flowing functions but then the transformation is immediately executed and destroyed (breaking the link between input and output args) before the function returns.</p>
<p>It should be noted that the close link between input and output args of a flowing function (like slice) requires that ndarray objects that are linked in such a way be kept alive beyond the point where they have gone out of scope from the point of view of Perl:</p>

<pre>  $x = zeroes(20);
  $y = $x-&gt;slice('2:4');
  undef $x;    # last reference to $x is now destroyed
</pre>
<p>Although $x should now be destroyed according to Perl's rules the underlying &quot;pdl&quot; structure must actually only be freed when $y also goes out of scope (since it still references internally some of $x's data). This example demonstrates that such a dataflow paradigm between PDL objects necessitates a special destruction algorithm that takes the links between ndarrays into account and couples the lifespan of those objects. The non-trivial algorithm is implemented in the function &quot;pdl_destroy&quot; in <i>pdlapi.c</i>. In fact, most of the code in <i>pdlapi.c</i> is concerned with making sure that ndarrays (&quot;pdl *&quot;s) are created, updated and freed at the right times depending on interactions with other ndarrays via PDL transformations (remember, &quot;pdl_trans&quot;).</p> <h3>Accessing children and parents of an ndarray</h3>
<p>When ndarrays are dynamically linked via transformations as suggested above input and output ndarrays are referred to as parents and children, respectively.</p>
<p>An example of processing the children of an ndarray is provided by the method &quot;badflag&quot; in PDL::Bad (before 2.079, it only operated on the children, though now it propagates to parents too).</p>
<p>Consider the following situation:</p>

<pre> pdl&gt; $x = rvals(7,7,{Centre=&gt;[3,4]});
 pdl&gt; $y = $x-&gt;slice('2:4,3:5');
 pdl&gt; ? vars
 PDL variables in package main::
 Name         Type   Dimension       Flow  State          Mem
 ----------------------------------------------------------------
 $x           Double D [7,7]                P            0.38Kb 
 $y           Double D [3,3]                -C           0.00Kb
</pre>
<p>Now, if I suddenly decide that $x should be flagged as possibly containing bad values, using</p>

<pre> pdl&gt; $x-&gt;badflag(1)
</pre>
<p>then I want the state of $y - its <i>child</i> - to be changed as well (since it will either share or inherit some of $x's data and so be also <i>bad</i>), so that I get a 'B' in the <i>State</i> field:</p>

<pre> pdl&gt; ? vars                    
 PDL variables in package main::
 Name         Type   Dimension       Flow  State          Mem
 ----------------------------------------------------------------
 $x           Double D [7,7]                PB           0.38Kb 
 $y           Double D [3,3]                -CB          0.00Kb
</pre>
<p>This bit of magic is performed by the &quot;propagate_badflag&quot; function, which is in <i>pdlapi.c</i>. Given an ndarray (&quot;pdl *it&quot;), the routine loops through each &quot;pdl_trans&quot; structure, where access to this structure is provided by the &quot;PDL_CHILDLOOP_THISCHILD&quot; macro. The <i>children</i> of the ndarray are stored in the &quot;pdls&quot; array, after the <i>parents</i>, hence the loop from &quot;i = ...nparents&quot; to &quot;i = ...npdls - 1&quot;. Once we have the pointer to the child ndarray, we can do what we want to it; here we change the value of the &quot;state&quot; variable, but the details are unimportant). What <b>is</b> important is that we call &quot;propagate_badflag&quot; on this ndarray, to ensure we loop through its children. This recursion ensures we get to all the <i>offspring</i> of a particular ndarray.</p>
<p>Access to <i>parents</i> is similar, with the &quot;for&quot; loop replaced by:</p>

<pre>        for( i = 0;
             i &lt; trans-&gt;vtable-&gt;nparents;
             i++ ) {
           /* do stuff with parent #i: trans-&gt;pdls[i] */
    }
</pre> <h3>What's in a transformation (&quot;pdl_trans&quot;)</h3>
<p>All transformations are implemented as structures</p>

<pre>  struct pdl_trans {
    int magicno; /* to detect memory overwrites */
    short flags; /* state of the trans */
    pdl_transvtable *vtable;   /* the all important vtable */
    int __datatype; /* the type of the transformation */
    void *params; /* Opaque pointer to &quot;compiled representation&quot; of transformation */
    pdl *pdls[]; /* The pdls involved in the transformation */
  };
</pre>
<p>The &quot;params&quot; member is an opaque pointer, typically to a C struct that holds the &quot;compiled representation&quot; (generated by PDL::PP), and is the way that information like &quot;OtherPars&quot; etc get communicated from invoking code to the &quot;redodims&quot; function - effectively a closure, in Perl/LISP terms. This is necessary because &quot;redodims&quot; is called by a PDL-internal function, and therefore must have a fixed parameter list.</p>
<p>The transformation identifies all &quot;pdl&quot;s involved in the trans</p>

<pre>  pdl *pdls[];
</pre>
<p>This is a C99 &quot;incomplete array type&quot;, and works because it is at the end of the struct - PDL allocates the correct amount of memory based on the &quot;npdls&quot; member of the &quot;vtable&quot;. The trans records the state</p>

<pre>  short flags;
</pre>
<p>and the datatype</p>

<pre>  int __datatype;
</pre>
<p>of the trans (to which all ndarrays must be converted unless they are explicitly typed, PDL functions created with PDL::PP make sure that these conversions are done as necessary). Most important is the pointer to the vtable (virtual table) that contains the actual functionality</p>

<pre> pdl_transvtable *vtable;
</pre>
<p>The vtable structure in turn looks something like (slightly simplified from <i>pdl.h</i> for clarity)</p>

<pre>  typedef struct pdl_transvtable {
    int flags;
    int nparents;   /* number of parent pdls (input) */
    int npdls;      /* number of child pdls (output) */
    char *per_pdl_flags;  /* optimization flags */
    pdl_error (*redodims)(pdl_trans *tr);  /* figure out dims of children */
    pdl_error (*readdata)(pdl_trans *tr);  /* flow parents to children  */
    pdl_error (*writebackdata)(pdl_trans *tr); /* flow backwards */
    pdl_error (*freetrans)(pdl_trans *tr, char);
    int structsize;
    char *name; /* the function's name */
  } pdl_transvtable;
</pre>
<p>The transformation and vtable code is hardly ever written by hand but rather generated by PDL::PP from concise descriptions.</p>
<p>Certain types of transformations can be optimized very efficiently obviating the need for explicit &quot;readdata&quot; and &quot;writebackdata&quot; methods. Those transformations are called <i>pdl_vaffine</i>. Most dimension manipulating functions (e.g., &quot;slice&quot;, &quot;xchg&quot;) belong to this class.</p>
<p>The basic trick is that parent and child of such a transformation work on the same (shared) block of data which they just choose to interpret differently (by using different &quot;dims&quot;, &quot;dimincs&quot; and &quot;offs&quot; on the same data, compare the &quot;pdl&quot; structure above). Each operation on an ndarray sharing data with another one in this way is therefore automatically flowed from child to parent and back -- after all they are reading and writing the same block of memory. This is currently not Perl thread safe -- no big loss since the whole PDL core is not reentrant.</p> <h3>Callback functions</h3>
<p><i>redodims</i></p>
<p>Works out the dimensions of ndarrays that need to be created and is called from within the API function that should be called to ensure that the dimensions of an ndarray are accessible (<i>pdlapi.c</i>):</p>

<pre>   pdl_error pdl_make_physdims(pdl *it)
</pre>
<p><i>readdata and writebackdata</i></p>
<p>Responsible for the actual computations of the child data from the parents or parent data from those of the children, respectively (the dataflow aspect). &quot;readdata&quot; populates the children from the parents, and &quot;writebackdata&quot; implements updating the parent(s) from the child(ren) if dataflow is part of that transformation. The PDL core makes sure that these are called as needed when ndarray data is accessed (lazy-evaluation). The general API function to ensure that an ndarray is up-to-date is</p>

<pre>  pdl_error pdl_make_physvaffine(pdl *it)
</pre>
<p>which should be called before accessing ndarray data from XS/C (see <i>Core.xs</i> for some examples).</p>
<p><i>freetrans</i></p>
<p>Frees dynamically allocated memory associated with the trans as needed. If &quot;redodims&quot; has previously been called, it will free any vaffine-associated memory. If the &quot;destroy&quot; parameter is true, it will also free any bespoke &quot;params&quot;-connected memory - this will not be the case if called before doing another &quot;redodims&quot;. Again, functions built with PDL::PP make sure that freeing via these callbacks happens at the right times.</p> <h3>Signatures: broadcasting over elementary operations</h3>
<p>Most of that functionality of PDL broadcasting (automatic iteration of elementary operations over multi-dim ndarrays) is implemented in the file <i>pdlbroadcast.c</i>.</p>
<p>The PDL::PP generated functions (in particular the &quot;readdata&quot; and &quot;writebackdata&quot; callbacks) use this infrastructure to make sure that the fundamental operation implemented by the trans is performed in agreement with PDL's broadcasting semantics.</p> <h3>Defining new PDL functions -- Glue code generation</h3>
<p>Please, see PDL::PP and examples in the PDL distribution. Implementation and syntax are currently far from perfect but it does a good job!</p> <h3>The Core struct</h3>
<p>As discussed in PDL::API, PDL uses a pointer to a structure to allow PDL modules access to its core routines. The definition of this structure (the &quot;Core&quot; struct) is in <i>pdlcore.h</i> (created by <i>pdlcore.h</i> in <i>Basic/Core</i>) and looks something like</p>

<pre> /* Structure to hold pointers core PDL routines so as to be used by 
  * many modules
  */
 struct Core {
    I32    Version;
    pdl*   (*SvPDLV)      ( SV*  );
    void   (*SetSV_PDL)   ( SV *sv, pdl *it );
    pdl*   (*pdlnew)      ( );
    pdl*   (*tmp)         ( );
    pdl*   (*create)      (int type);
    pdl_error (*destroy)     (pdl *it);
    ...
 }
 typedef struct Core Core;
</pre>
<p>The first field of the structure (&quot;Version&quot;) is used to ensure consistency between modules at run time; the following code is placed in the BOOT section of the generated xs code:</p>

<pre> if (PDL-&gt;Version != PDL_CORE_VERSION)
   Perl_croak(aTHX_ &quot;Foo needs to be recompiled against the newly installed PDL&quot;);
</pre>
<p>If you add a new field to the <i>Core</i> struct you should:</p>
<ul> <li>discuss it on the pdl porters email list (pdl-devel@lists.sourceforge.net) and use the techniques in PDL::FAQ 4.11.</li> <li>increase by 1 the value of the &quot;PDL_CORE_VERSION&quot; C macro used to populate the Version field, in <i>pdlcore.h</i>.</li> <li>add documentation (e.g. to PDL::API) if it's a &quot;useful&quot; function for external module writers (as well as ensuring the code is as well documented as the rest of PDL ;)</li>
</ul> <h2>BUGS</h2>
<p>This description is far from perfect. If you need more details or something is still unclear please ask on the pdl-devel mailing list (pdl-devel@lists.sourceforge.net).</p> <h2>AUTHOR</h2>
<p>Copyright(C) 1997 Tuomas J. Lukka (lukka@fas.harvard.edu), 2000 Doug Burke (djburke@cpan.org), 2002 Christian Soeller &amp; Doug Burke, 2013 Chris Marshall.</p>
