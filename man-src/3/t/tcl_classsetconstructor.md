---
title: "tcl_classsetconstructor(3)"
name: "tcl_classsetconstructor"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_classsetconstructor/"
description: "Tcl_ClassSetConstructor, Tcl_ClassSetDestructor, Tcl_MethodDeclarerClass, Tcl_MethodDeclarerObject, Tcl_MethodIsPublic, Tcl_MethodIsType, Tcl_MethodName, Tcl_NewInstanceMethod, Tcl_NewMethod, Tcl_ObjectContextInvokeNext, Tcl_ObjectContextIsFiltering, Tcl_ObjectContextMethod, Tcl_ObjectContextObject, Tcl_ObjectContextSkippedArgs – manipulate methods and method-call contexts"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_ClassSetConstructor, Tcl_ClassSetDestructor, Tcl_MethodDeclarerClass, Tcl_MethodDeclarerObject, Tcl_MethodIsPublic, Tcl_MethodIsType, Tcl_MethodName, Tcl_NewInstanceMethod, Tcl_NewMethod, Tcl_ObjectContextInvokeNext, Tcl_ObjectContextIsFiltering, Tcl_ObjectContextMethod, Tcl_ObjectContextObject, Tcl_ObjectContextSkippedArgs - manipulate methods and method-call contexts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tclOO.h&gt;
Tcl_Method
Tcl_NewMethod(interp, class, nameObj, isPublic,
              methodTypePtr, clientData)
Tcl_Method
Tcl_NewInstanceMethod(interp, object, nameObj, isPublic,
                      methodTypePtr, clientData)
Tcl_ClassSetConstructor(interp, class, method)
Tcl_ClassSetDestructor(interp, class, method)
Tcl_Class
Tcl_MethodDeclarerClass(method)
Tcl_Object
Tcl_MethodDeclarerObject(method)
Tcl_Obj *
Tcl_MethodName(method)
int
Tcl_MethodIsPublic(method)
int
Tcl_MethodIsType(method, methodTypePtr, clientDataPtr)
int
Tcl_ObjectContextInvokeNext(interp, context, objc, objv, skip)
int
Tcl_ObjectContextIsFiltering(context)
Tcl_Method
Tcl_ObjectContextMethod(context)
Tcl_Object
Tcl_ObjectContextObject(context)
int
Tcl_ObjectContextSkippedArgs(context)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in/out)</dt> 
<dd>The interpreter holding the object or class to create or update a method in.</dd> 
<dt>Tcl_Object <i>object</i> (in)</dt> 
<dd>The object to create the method in.</dd> 
<dt>Tcl_Class <i>class</i> (in)</dt> 
<dd>The class to create the method in.</dd> 
<dt>Tcl_Obj <i>*nameObj</i> (in)</dt> 
<dd>The name of the method to create. Should not be NULL unless creating constructors or destructors.</dd> 
<dt>int <i>isPublic</i> (in)</dt> 
<dd>A flag saying what the visibility of the method is. The only supported public values of this flag are 0 for a non-exported method, and 1 for an exported method.</dd> 
<dt>Tcl_MethodType <i>*methodTypePtr</i> (in)</dt> 
<dd>A description of the type of the method to create, or the type of method to compare against.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>A piece of data that is passed to the implementation of the method without interpretation.</dd> 
<dt>ClientData <i>*clientDataPtr</i> (out)</dt> 
<dd>A pointer to a variable in which to write the <i>clientData</i> value supplied when the method was created. If NULL, the <i>clientData</i> value will not be retrieved.</dd> 
<dt>Tcl_Method <i>method</i> (in)</dt> 
<dd>A reference to a method to query.</dd> 
<dt>Tcl_ObjectContext <i>context</i> (in)</dt> 
<dd>A reference to a method-call context. Note that client code <i>must not</i> retain a reference to a context.</dd> 
<dt>int <i>objc</i> (in)</dt> 
<dd>The number of arguments to pass to the method implementation.</dd> 
<dt>Tcl_Obj *const <i>*objv</i> (in)</dt> 
<dd>An array of arguments to pass to the method implementation.</dd> 
<dt>int <i>skip</i> (in)</dt> 
<dd>The number of arguments passed to the method implementation that do not represent &quot;real&quot; arguments. <pre>    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>A method is an operation carried out on an object that is associated with the object. Every method must be attached to either an object or a class; methods attached to a class are associated with all instances (direct and indirect) of that class.</p>
<p>Given a method, the entity that declared it can be found using <b>Tcl_MethodDeclarerClass</b> which returns the class that the method is attached to (or NULL if the method is not attached to any class) and <b>Tcl_MethodDeclarerObject</b> which returns the object that the method is attached to (or NULL if the method is not attached to an object). The name of the method can be retrieved with <b>Tcl_MethodName</b> and whether the method is exported is retrieved with <b>Tcl_MethodIsPublic</b>. The type of the method can also be introspected upon to a limited degree; the function <b>Tcl_MethodIsType</b> returns whether a method is of a particular type, assigning the per-method <i>clientData</i> to the variable pointed to by <i>clientDataPtr</i> if (that is non-NULL) if the type is matched.</p> <h3>METHOD CREATION</h3>
<p>Methods are created by <b>Tcl_NewMethod</b> and <b>Tcl_NewInstanceMethod</b>, which create a method attached to a class or an object respectively. In both cases, the <i>nameObj</i> argument gives the name of the method to create, the <i>isPublic</i> argument states whether the method should be exported initially, the <i>methodTypePtr</i> argument describes the implementation of the method (see the <b>METHOD TYPES</b> section below) and the <i>clientData</i> argument gives some implementation-specific data that is passed on to the implementation of the method when it is called.</p>
<p>When the <i>nameObj</i> argument to <b>Tcl_NewMethod</b> is NULL, an unnamed method is created, which is used for constructors and destructors. Constructors should be installed into their class using the <b>Tcl_ClassSetConstructor</b> function, and destructors (which must not require any arguments) should be installed into their class using the <b>Tcl_ClassSetDestructor</b> function. Unnamed methods should not be used for any other purpose, and named methods should not be used as either constructors or destructors. Also note that a NULL <i>methodTypePtr</i> is used to provide internal signaling, and should not be used in client code.</p> <h3>METHOD CALL CONTEXTS</h3>
<p>When a method is called, a method-call context reference is passed in as one of the arguments to the implementation function. This context can be inspected to provide information about the caller, but should not be retained beyond the moment when the method call terminates.</p>
<p>The method that is being called can be retrieved from the context by using <b>Tcl_ObjectContextMethod</b>, and the object that caused the method to be invoked can be retrieved with <b>Tcl_ObjectContextObject</b>. The number of arguments that are to be skipped (e.g. the object name and method name in a normal method call) is read with <b>Tcl_ObjectContextSkippedArgs</b>, and the context can also report whether it is working as a filter for another method through <b>Tcl_ObjectContextIsFiltering</b>.</p>
<p>During the execution of a method, the method implementation may choose to invoke the stages of the method call chain that come after the current method implementation. This (the core of the <b>next</b> command) is done using <b>Tcl_ObjectContextInvokeNext</b>. Note that this function does not manipulate the call-frame stack, unlike the <b>next</b> command; if the method implementation has pushed one or more extra frames on the stack as part of its implementation, it is also responsible for temporarily popping those frames from the stack while the <b>Tcl_ObjectContextInvokeNext</b> function is executing. Note also that the method-call context is <i>never</i> deleted during the execution of this function.</p> <h2>METHOD TYPES</h2>
<p>The types of methods are described by a pointer to a Tcl_MethodType structure, which is defined as:</p>
 <pre>typedef struct {
    int <i>version</i>;
    const char *<i>name</i>;
    Tcl_MethodCallProc *<i>callProc</i>;
    Tcl_MethodDeleteProc *<i>deleteProc</i>;
    Tcl_CloneProc *<i>cloneProc</i>;
} <b>Tcl_MethodType</b>;</pre> <p>The <i>version</i> field allows for future expansion of the structure, and should always be declared equal to TCL_OO_METHOD_VERSION_CURRENT. The <i>name</i> field provides a human-readable name for the type, and is the value that is exposed via the <b>info class methodtype</b> and <b>info object methodtype</b> Tcl commands.</p>
<p>The <i>callProc</i> field gives a function that is called when the method is invoked; it must never be NULL.</p>
<p>The <i>deleteProc</i> field gives a function that is used to delete a particular method, and is called when the method is replaced or removed; if the field is NULL, it is assumed that the method's <i>clientData</i> needs no special action to delete.</p>
<p>The <i>cloneProc</i> field is either a function that is used to copy a method's <i>clientData</i> (as part of <b>Tcl_CopyObjectInstance</b>) or NULL to indicate that the <i>clientData</i> can just be copied directly.</p> <h3>TCL_METHODCALLPROC FUNCTION SIGNATURE</h3>
<p>Functions matching this signature are called when the method is invoked.</p>
 <pre>typedef int <b>Tcl_MethodCallProc</b>(
        ClientData <i>clientData</i>,
        Tcl_Interp *<i>interp</i>,
        Tcl_ObjectContext <i>objectContext</i>,
        int <i>objc</i>,
        Tcl_Obj *const *<i>objv</i>);</pre> <p>The <i>clientData</i> argument to a Tcl_MethodCallProc is the value that was given when the method was created, the <i>interp</i> is a place in which to execute scripts and access variables as well as being where to put the result of the method, and the <i>objc</i> and <i>objv</i> fields give the parameter objects to the method. The calling context of the method can be discovered through the <i>objectContext</i> argument, and the return value from a Tcl_MethodCallProc is any Tcl return code (e.g. TCL_OK, TCL_ERROR).</p> <h3>TCL_METHODDELETEPROC FUNCTION SIGNATURE</h3>
<p>Functions matching this signature are used when a method is deleted, whether through a new method being created or because the object or class is deleted.</p>
 <pre>typedef void <b>Tcl_MethodDeleteProc</b>(
        ClientData <i>clientData</i>);</pre> <p>The <i>clientData</i> argument to a Tcl_MethodDeleteProc will be the same as the value passed to the <i>clientData</i> argument to <b>Tcl_NewMethod</b> or <b>Tcl_NewInstanceMethod</b> when the method was created.</p> <h3>TCL_CLONEPROC FUNCTION SIGNATURE</h3>
<p>Functions matching this signature are used to copy a method when the object or class is copied using <b>Tcl_CopyObjectInstance</b> (or <b>oo::copy</b>).</p>
 <pre>typedef int <b>Tcl_CloneProc</b>(
        Tcl_Interp *<i>interp</i>,
        ClientData <i>oldClientData</i>,
        ClientData *<i>newClientDataPtr</i>);</pre> <p>The <i>interp</i> argument gives a place to write an error message when the attempt to clone the object is to fail, in which case the clone procedure must also return TCL_ERROR; it should return TCL_OK otherwise. The <i>oldClientData</i> field to a Tcl_CloneProc gives the value from the method being copied from, and the <i>newClientDataPtr</i> field will point to a variable in which to write the value for the method being copied to.</p> <h2>SEE ALSO</h2>
<p>Class(3tcl), oo::class(3tcl), oo::define(3tcl), oo::<a href="/docs/linux/man/3-object/">object</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>constructor, method, object</p>
