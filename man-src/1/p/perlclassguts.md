---
title: "perlclassguts(1)"
name: "perlclassguts"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlclassguts/"
description: "perlclassguts – Internals of how \"feature 'class'\" and class syntax works"
---

<p>perlclassguts – Internals of how &quot;feature 'class'&quot; and class syntax works</p> <h2>DESCRIPTION</h2>
<p>This document provides in-depth information about the way in which the perl interpreter implements the &quot;feature 'class'&quot; syntax and overall behaviour. It is not intended as an end-user guide on how to use the feature. For that, see perlclass.</p>
<p>The reader is assumed to be generally familiar with the perl interpreter internals overall. For a more general overview of these details, see also perlguts.</p> <h2>DATA STORAGE</h2> <h3>Classes</h3>
<p>A class is fundamentally a package, and exists in the symbol table as an HV with an aux structure in exactly the same way as a non-class package. It is distinguished from a non-class package by the fact that the HvSTASH_IS_CLASS() macro will return true on it.</p>
<p>Extra information relating to it being a class is stored in the &quot;struct xpvhv_aux&quot; structure attached to the stash, in the following fields:</p>

<pre>    HV          *xhv_class_superclass;
    CV          *xhv_class_initfields_cv;
    AV          *xhv_class_adjust_blocks;
    PADNAMELIST *xhv_class_fields;
    PADOFFSET    xhv_class_next_fieldix;
    HV          *xhv_class_param_map;
</pre>
<ul> <li>&quot;xhv_class_superclass&quot; will be &quot;NULL&quot; for a class with no superclass. It will point directly to the stash of the parent class if one has been set with the :isa() class attribute.</li> <li>&quot;xhv_class_initfields_cv&quot; will contain a &quot;CV *&quot; pointing to a function to be invoked as part of the constructor of this class or any subclass thereof. This CV is responsible for initializing all the fields defined by this class for a new instance. This CV will be an anonymous real function - i.e. while it has no name and no GV, it is <i>not</i> a protosub and may be directly invoked.</li> <li>&quot;xhv_class_adjust_blocks&quot; may point to an AV containing CV pointers to each of the &quot;ADJUST&quot; blocks defined on the class. If the class has a superclass, this array will additionally contain duplicate pointers of the CVs of its parent class. The AV is created lazily the first time an element is pushed to it; it is valid for there not to be one, and this pointer will be &quot;NULL&quot; in that case. <p>The CVs are stored directly, not via RVs. Each CV will be an anonymous real function.</p> </li> <li>&quot;xhv_class_fields&quot; will point to a &quot;PADNAMELIST&quot; containing &quot;PADNAME&quot;s, each being one defined field of the class. They are stored in order of declaration. Note however, that the index into this array will not necessarily be equal to the &quot;fieldix&quot; of each field, because in the case of a subclass, the array will begin at zero but the index of the first field in it will be non-zero if its parent class contains any fields at all. <p>For more information on how individual fields are represented, see &quot;Fields&quot;.</p> </li> <li>&quot;xhv_class_next_fieldix&quot; gives the field index that will be assigned to the next field to be added to the class. It is only useful at compile-time.</li> <li>&quot;xhv_class_param_map&quot; may point to an HV which maps field &quot;:param&quot; attribute names to the field index of the field with that name. This mapping is copied from parent classes; each class will contain the sum total of all its parents in addition to its own.</li>
</ul> <h3>Fields</h3>
<p>A field is still fundamentally a lexical variable declared in a scope, and exists in the &quot;PADNAMELIST&quot; of its corresponding CV. Methods and other method-like CVs can still capture them exactly as they can with regular lexicals. A field is distinguished from other kinds of pad entry in that the PadnameIsFIELD() macro will return true on it.</p>
<p>Extra information relating to it being a field is stored in an additional structure accessible via the PadnameFIELDINFO() macro on the padname. This structure has the following fields:</p>

<pre>    PADOFFSET  fieldix;
    HV        *fieldstash;
    OP        *defop;
    SV        *paramname;
    bool       def_if_undef;
    bool       def_if_false;
</pre>
<ul> <li>&quot;fieldix&quot; stores the &quot;field index&quot; of the field; that is, the index into the instance field array where this field's value will be stored. Note that the first index in the array is not specially reserved. The first field in a class will start from field index 0.</li> <li>&quot;fieldstash&quot; stores a pointer to the stash of the class that defined this field. This is necessary in case there are multiple classes defined within the same scope; it is used to disambiguate the fields of each.  <pre>    {
        class C1; field $x;
        class C2; field $x;
    }
    </pre> </li> <li>&quot;defop&quot; may store a pointer to a defaulting expression optree for this field. Defaulting expressions are optional; this field may be &quot;NULL&quot;.</li> <li>&quot;paramname&quot; may point to a regular string SV containing the &quot;:param&quot; name attribute given to the field. If none, it will be &quot;NULL&quot;.</li> <li>One of &quot;def_if_undef&quot; and &quot;def_if_false&quot; will be true if the defaulting expression was set using the &quot;//=&quot; or &quot;||=&quot; operators respectively.</li>
</ul> <h3>Methods</h3>
<p>A method is still fundamentally a CV, and has the same basic representation as one. It has an optree and a pad, and is stored via a GV in the stash of its containing package. It is distinguished from a non-method CV by the fact that the CvIsMETHOD() macro will return true on it.</p>
<p>(Note: This macro should not be confused with the one that was previously called CvMETHOD(). That one does not relate to the class system, and was renamed to CvNOWARN_AMBIGUOUS() to avoid this confusion.)</p>
<p>There is currently no extra information that needs to be stored about a method CV, so the structure does not add any new fields.</p> <h3>Instances</h3>
<p>Object instances are represented by an entirely new SV type, whose base type is &quot;SVt_PVOBJ&quot;. This should still be blessed into its class stash and wrapped in an RV in the usual manner for classical object.</p>
<p>As these are their own unique container type, distinct from hashes or arrays, the core &quot;builtin::reftype&quot; function returns a new value when asked about these. That value is &quot;OBJECT&quot;.</p>
<p>Internally, such an object is an array of SV pointers whose size is fixed at creation time (because the number of fields in a class is known after compilation). An object instance stores the max field index within it (for basic error-checking on access), and a fixed-size array of SV pointers storing the individual field values.</p>
<p>Fields of array and hash type directly store AV or HV pointers into the array; they are not stored via an intervening RV.</p> <h2>API</h2>
<p>The data structures described above are supported by the following API functions.</p> <h3>Class Manipulation</h3>
<p><i>class_setup_stash</i></p>

<pre>    void class_setup_stash(HV *stash);
</pre>
<p>Called by the parser on encountering the &quot;class&quot; keyword. It upgrades the stash into being a class and prepares it for receiving class-specific items like methods and fields.</p>
<p><i>class_seal_stash</i></p>

<pre>    void class_seal_stash(HV *stash);
</pre>
<p>Called by the parser at the end of a &quot;class&quot; block, or for unit classes its containing scope. This function performs various finalisation activities that are required before instances of the class can be constructed, but could not have been done until all the information about the members of the class is known.</p>
<p>Any additions to or modifications of the class under compilation must be performed between these two function calls. Classes cannot be modified once they have been sealed.</p>
<p><i>class_add_field</i></p>

<pre>    void class_add_field(HV *stash, PADNAME *pn);
</pre>
<p>Called by <i>pad.c</i> as part of defining a new field name in the current pad. Note that this function does <i>not</i> create the padname; that must already be done by <i>pad.c</i>. This API function simply informs the class that the new field name has been created and is now available for it.</p>
<p><i>class_add_ADJUST</i></p>

<pre>    void class_add_ADJUST(HV *stash, CV *cv);
</pre>
<p>Called by the parser once it has parsed and constructed a CV for a new &quot;ADJUST&quot; block. This gets added to the list stored by the class.</p> <h3>Field Manipulation</h3>
<p><i>class_prepare_initfield_parse</i></p>

<pre>    void class_prepare_initfield_parse();
</pre>
<p>Called by the parser just before parsing an initializing expression for a field variable. This makes use of a suspended compcv to combine all the field initializing expressions into the same CV.</p>
<p><i>class_set_field_defop</i></p>

<pre>    void class_set_field_defop(PADNAME *pn, OPCODE defmode, OP *defop);
</pre>
<p>Called by the parser after it has parsed an initializing expression for the field. Sets the defaulting expression and mode of application. &quot;defmode&quot; should either be zero, or one of &quot;OP_ORASSIGN&quot; or &quot;OP_DORASSIGN&quot; depending on the defaulting mode.</p>
<p><i>padadd_FIELD</i></p>

<pre>    #define padadd_FIELD
</pre>
<p>This flag constant tells the &quot;pad_add_name_*&quot; family of functions that the new name should be added as a field. There is no need to call class_add_field(); this will be done automatically.</p> <h3>Method Manipulation</h3>
<p><i>class_prepare_method_parse</i></p>

<pre>    void class_prepare_method_parse(CV *cv);
</pre>
<p>Called by the parser after start_subparse() but immediately before doing anything else. This prepares the &quot;PL_compcv&quot; for parsing a method; arranging for the &quot;CvIsMETHOD&quot; test to be true, adding the $self lexical, and any other activities that may be required.</p>
<p><i>class_wrap_method_body</i></p>

<pre>    OP *class_wrap_method_body(OP *o);
</pre>
<p>Called by the parser at the end of parsing a method body into an optree but just before wrapping it in the eventual CV. This function inserts extra ops into the optree to make the method work correctly.</p> <h3>Object Instances</h3>
<p><i>SVt_PVOBJ</i></p>

<pre>    #define SVt_PVOBJ
</pre>
<p>An SV type constant used for comparison with the SvTYPE() macro.</p>
<p><i>ObjectMAXFIELD</i></p>

<pre>    SSize_t ObjectMAXFIELD(sv);
</pre>
<p>A function-like macro that obtains the maximum valid field index that can be accessed from the &quot;ObjectFIELDS&quot; array.</p>
<p><i>ObjectFIELDS</i></p>

<pre>    SV **ObjectFIELDS(sv);
</pre>
<p>A function-like macro that obtains the fields array directly out of an object instance. Fields can be accessed by their field index, from 0 up to the maximum valid index given by &quot;ObjectMAXFIELD&quot;.</p> <h2>OPCODES</h2> <h3>OP_METHSTART</h3>
<pre>    newUNOP_AUX(OP_METHSTART, ...);
</pre>
<p>An &quot;OP_METHSTART&quot; is an &quot;UNOP_AUX&quot; which must be present at the start of a method CV in order to make it work properly. This is inserted by class_wrap_method_body(), and even appears before any optree fragment associated with signature argument checking or extraction.</p>
<p>This op is responsible for shifting the value of $self out of the arguments list and binding any field variables that the method requires access to into the pad. The AUX vector will contain details of the field/pad index pairings required.</p>
<p>This op also performs sanity checking on the invocant value. It checks that it is definitely an object reference of a compatible class type. If not, an exception is thrown.</p>
<p>If the &quot;op_private&quot; field includes the &quot;OPpINITFIELDS&quot; flag, this indicates that the op begins the special &quot;xhv_class_initfields_cv&quot; CV. In this case it should additionally take the second value from the arguments list, which should be a plain HV pointer (<i>directly</i>, not via RV). and bind it to the second pad slot, where the generated optree will expect to find it.</p> <h3>OP_INITFIELD</h3>
<p>An &quot;OP_INITFIELD&quot; is only invoked as part of the &quot;xhv_class_initfields_cv&quot; CV during the construction phase of an instance. This is the time that the individual SVs that make up the mutable fields of the instance (including AVs and HVs) are actually assigned into the &quot;ObjectFIELDS&quot; array. The &quot;OPpINITFIELD_AV&quot; and &quot;OPpINITFIELD_HV&quot; private flags indicate whether it is creating an AV or HV; if neither is set then an SV is created.</p>
<p>If the op has the &quot;OPf_STACKED&quot; flag it expects to find an initializing value on the stack. For SVs this is the topmost SV on the data stack. For AVs and HVs it expects a marked list.</p> <h2>COMPILE-TIME BEHAVIOUR</h2> <h3>&quot;ADJUST&quot; Phasers</h3>
<p>During compiletime, parsing of an &quot;ADJUST&quot; phaser is handled in a fundamentally different way to the existing perl phasers (&quot;BEGIN&quot;, etc...)</p>
<p>Rather than taking the usual route, the tokenizer recognises that the &quot;ADJUST&quot; keyword introduces a phaser block. The parser then parses the body of this block similarly to how it would parse an (anonymous) method body, creating a CV that has no name GV. This is then inserted directly into the class information by calling &quot;class_add_ADJUST&quot;, entirely bypassing the symbol table.</p> <h3>Attributes</h3>
<p>During compilation, attributes of both classes and fields are handled in a different way to existing perl attributes on subroutines and lexical variables.</p>
<p>The parser still forms an &quot;OP_LIST&quot; optree of &quot;OP_CONST&quot; nodes, but these are passed to the &quot;class_apply_attributes&quot; or &quot;class_apply_field_attributes&quot; functions. Rather than using a class lookup for a method in the class being parsed, a fixed internal list of known attributes is used to find functions to apply the attribute to the class or field. In future this may support user-supplied extension attribute, though at present it only recognises ones defined by the core itself.</p> <h3>Field Initializing Expressions</h3>
<p>During compilation, the parser makes use of a suspended compcv when parsing the defaulting expression for a field. All the expressions for all the fields in the class share the same suspended compcv, which is then compiled up into the same internal CV called by the constructor to initialize all the fields provided by that class.</p> <h2>RUNTIME BEHAVIOUR</h2> <h3>Constructor</h3>
<p>The generated constructor for a class itself is an XSUB which performs three tasks in order: it creates the instance SV itself, invokes the field initializers, then invokes the ADJUST block CVs. The constructor for any class is always the same basic shape, regardless of whether the class has a superclass or not.</p>
<p>The field initializers are collected into a generated optree-based CV called the field initializer CV. This is the CV which contains all the optree fragments for the field initializing expressions. When invoked, the field initializer CV might make a chained call to the superclass initializer if one exists, before invoking all of the individual field initialization ops. The field initializer CV is invoked with two items on the stack; being the instance SV and a direct HV containing the constructor parameters. Note carefully: this HV is passed <i>directly</i>, not via an RV reference. This is permitted because both the caller and the callee are directly generated code and not arbitrary pure-perl subroutines.</p>
<p>The ADJUST block CVs are all collected into a single flat list, merging all of the ones defined by the superclass as well. They are all invoked in order, after the field initializer CV.</p> <h3>$self Access During Methods</h3>
<p>When class_prepare_method_parse() is called, it arranges that the pad of the new CV body will begin with a lexical called $self. Because the pad should be freshly-created at this point, this will have the pad index of 1. The function checks this and aborts if that is not true.</p>
<p>Because of this fact, code within the body of a method or method-like CV can reliably use pad index 1 to obtain the invocant reference. The &quot;OP_INITFIELD&quot; opcode also relies on this fact.</p>
<p>In similar fashion, during the &quot;xhv_class_initfields_cv&quot; the next pad slot is relied on to store the constructor parameters HV, at pad index 2.</p> <h2>AUTHORS</h2>
<p>Paul Evans</p>
