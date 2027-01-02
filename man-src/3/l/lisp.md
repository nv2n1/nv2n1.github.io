---
title: "lisp(3)"
name: "lisp"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lisp/"
description: "lisp(3gv) lisp(3gv)"
---

<p>lisp(3gv)							 lisp(3gv)</p>

<p>NAME <br/> geomview lisp interpreter</p>
<p>NOTE <br/> This document describes the geomview 1.3 lisp interpreter. <br/> This version is incompatible with previous versions in <br/> several ways. Since the previous one was used mostly just <br/> by Geometry Center staff, I am not going to write a docu- <br/> ment detailing the changes. The geomview lisp interpreter <br/> is not very well documented in general because I am <br/> strongly	 considering phasing it out and replacing it with <br/> a real lisp interpreter in a future version of	geomview. <br/> If you have any questions about the current version or how <br/> to convert programs from an older version please contact <br/> me directly [ mbp@geomtech.com ].</p>

<p>SYNOPSIS <br/> #include &quot;lisp.h&quot;</p>
<p> <br/> void	 LInit(); <br/> Lake *	 LakeDefine(FILE *streamin, FILE *streamout, void *river); <br/> void	 LakeFree(Lake *lake); <br/> LObject * LNew(LType *type, LCell *cell); <br/> LObject * LRefIncr(LObject *obj); <br/> void	 LRefDecr(LObject *obj); <br/> void	 LWrite(FILE *fp, LObject *obj); <br/> void	 LFree(LObject *obj); <br/> LObject	 * LCopy(LObject *obj); <br/> LObject * LSexpr(Lake *lake); <br/> LObject * LEval(LObject *obj); <br/> LObject * LEvalSexpr(Lake *lake); <br/> LList	 * LListNew(); <br/> LList	 * LListAppend(LList *list, LObject *obj); <br/> void	 LListFree(LList *list); <br/> LList *	 LListCopy(LList *list); <br/> LObject * LListEntry(LList *list, int n); <br/> int	 LListLength(LList *list); <br/> int	 LParseArgs(char *name, Lake *lake, LList *args, ...); <br/> int	 LDefun(char *name, LObjectFunc func, char *help); <br/> void	 LListWrite(FILE *fp, LList *list); <br/> LInterest * LInterestList(char *funcname); <br/> LObject * LEvalFunc(char *name, ...); <br/> int	 LArgClassValid(LType *type); <br/> void	 LHelpDef(char *key, char *message);</p>
<p> <br/> LDEFINE(name, ltype, doc)</p>
<p> <br/> LDECLARE((name,	LBEGIN, 	 ..., 	 LEND));</p>

<p>Geometry Center		 Oct 22 1992				1</p>

<p>lisp(3)							 lisp(3)</p>

<p>DESCRIPTION <br/> Geomview	 contains a minimal lisp interpreter for parsing <br/> and evaluating commands.	 This lisp interpreter is part of <br/> the &quot;-loogutil&quot;	 library and thus any program which links <br/> with this library may use the interpreter. This	 provides <br/> a simple but powerful way to build up a command language.</p>
<p> <br/> This manual page assumes that you are familiar	with the <br/> syntax of lisp. The first part describes the basics of <br/> using the interpreter. Some gory details that don't con- <br/> cern most users then follow.</p>
<p> <br/> The main steps in using the lisp interpreter are</p>
<p>	 1. call Linit() to initialize the interpreter 	 2. make calls to LDefun(), one for each lisp function you want the 	 interpreter to know about 	 3. define the &quot;i/o lake&quot; 	 4. parse input with calls to LSexpr() and evaluate the resulting 	 lisp objects with LEval() (or use LEvalSexpr() to combine both steps).</p>
<p> <br/> For example the following code defines a single function <br/> &quot;f&quot; and executes commands from standard input:</p>
<p>	 #include &quot;lisp.h&quot; 	 Lake *lake; 	 LObject *obj, *val;</p>
<p>	 LInit(); 	 LDefun(&quot;f&quot;, f, NULL); 	 lake = LakeDefine(stdin, stdout, NULL); 	 while (!feof(stdin)) { 	 obj = LSexpr(lake); 	 val = LEval(obj); 	 LFree(obj); 	 LFree(val); 	 }</p>
<p> <br/> The second argument to LDefun()	is a function	 pointer; <br/> LDefun()	 sets up a correspondence between the string &quot;f&quot; <br/> and the function f, which is assumed to have been previ- <br/> ously declared.	 The section FUNCTION DEFINITIONS below <br/> gives the expected call syntax and behavior of such func- <br/> tions.	(The third argument to LDefun() is a pointer to a <br/> string which documents the function and may be NULL if you <br/> don't care about documentation.) LakeDefine() defines an <br/> i/o lake; this is a generalization of the notion of an i/o <br/> stream.	 Most programs don't need to use the generaliza- <br/> tion, though, and can simply pass FILE pointers as LakeDe- <br/> fine()'s	 first	two arguments and NULL as the third one. <br/> The section LAKES below gives the details for those who <br/> are interested.	 LSexpr() [which stands for Lisp Symbolic <br/> EXPRession] parses a single lisp expression from the lake, <br/> returning a lisp object which represents that expression.</p>

<p>Geometry Center		 Oct 22 1992				2</p>

<p>lisp(3)							 lisp(3)</p>

<p> <br/> The lisp object is returned as an LObject pointer, which <br/> points to an opaque structure containing a representation <br/> of the expression. LEval() then evaluates the object; it <br/> is during the	call to LEval() that the action of the <br/> expression takes place.	Note that the last two	lines of <br/> code in this example could have been replaced by the sin- <br/> gle line LEval(LSexpr(lake)) or, more efficiently, by LEv- <br/> alSexpr(lake).</p>

<p>FUNCTION DEFINITIONS <br/> The functions defined by calls to LDefun() are expected to <br/> have a certain call syntax; LEval() calls them	 when it <br/> encounters a call to the lisp function named with the cor- <br/> responding string. The	macro LDEFINE	is provided for <br/> declaring them.	For example:</p>
<p>	 LDEFINE(f, LSTRING, &quot;(f a b) returns a string representing the0um of the integer a with the floating point number b.&quot;) 	 { 	 int a; 	 float b; 	 char buf[20], *s;</p>
<p>	 LDECLARE((&quot;f&quot;, LBEGIN, 		 LINT, &amp;a, 		 LFLOAT, &amp;b, 		 LEND)); 	 sprintf(buf,&quot;%f&quot;,a+b); 	 s = strdup(buf); 	 return LNew(LSTRING, &amp;s); 	 }</p>
<p> <br/> The important things about this function are:</p>
<p>	 1. It is declared with the LDEFINE macro, the general syntax 	 of which is LDEFINE(name, type, helpstr).	 name should be 	 a valid C identifer and will be used to construct the actual 	 name of the C function by prepending an 'L' and the name of 	 the help string by prepending an 'H'. type should be a lisp 	 object type identifier (see below) and determines the type 	 of object that the function returns. helpstr is a documentation 	 string.</p>
<p>	 2. The use of the LDECLARE macro. More about this below.</p>
<p>	 3. It returns an LObject *.	All lisp functions must actually 	 return a value. If you don't care what value they return 	 you can return one of the pre-defined values Lnil or Lt 	 (and specify LVOID as the type in the LDEFINE header).</p>
<p> <br/> This particular	 example is a	 function which takes two <br/> arguments, an int and a float, and returns a string object <br/> representing their sum. A lisp call to this function <br/> might look like &quot;(f 1 3.4)&quot;.</p>

<p>Geometry Center		 Oct 22 1992				3</p>

<p>lisp(3)							 lisp(3)</p>

<p> <br/> The LDECLARE macro, defined in lisp.h, sets up the corre- <br/> spondence between variables in the C code and arguments in <br/> the lisp call to the function. Note that the arguments to <br/> LDECLARE are delimited by *two* pairs of parentheses (this <br/> is because C does not allow macros with a variable number <br/> of arguments; LDECLARE	 thus actually takes one argument <br/> which is a parenthesized list of an arbitrary number of <br/> items).	The general usage of LDECLARE is</p>
<p>	 LDECLARE(( name, LBEGIN, 		 &lt;argspec&gt;, 		 ..., 		 LEND ));</p>
<p> <br/> where name is	the name of the function (as specified to <br/> LDefun()). &lt;argspec&gt; is an argument specification, which <br/> in general consists of a lisp type identifier followed by <br/> an address. The identifier indicates the data type of the <br/> argument. The	builtin	 type identifiers are LINT (inte- <br/> ger), LFLOAT (float), LSTRING (string), LLOBJECT (lisp <br/> object),	 and LLIST (lisp list). Applications may define <br/> additional types whose identifiers may also be used here; <br/> see the	 section CUSTOM LISP	TYPES below for details. <br/> There may be any number of &lt;argspec&gt;'s; the last	 must be <br/> followed by the special keyword LEND.</p>

<p>STOP HERE <br/> Most users of the lisp interpreter can stop reading this <br/> man page here. What follows is only used in advanced sit- <br/> uations.</p>

<p>EVALUATION OF FUNCTION ARGUMENTS <br/> Normally the lisp interpreter evaluates function arguments <br/> before passing them to the function; to prevent this eval- <br/> uation from happening	you can insert the special token <br/> LHOLD in an LDECLARE argument specification before the <br/> type keyword. For example</p>
<p>	 LHOLD, LLIST, &amp;list,</p>
<p> <br/> specifies an unevalutated list argument. This feature is <br/> really useful only for LLIST, LLOBJECT,	and array types <br/> (see below) since the other types evalutate to themselves.</p>

<p>ARRAYS <br/> In general an &lt;argspec&gt; in the LDECLARE call consists of a <br/> keyword	followed by the address of a scalar data type. <br/> Since it is relatively common to use a lisp list to repre- <br/> sent an	 array	of values, however, the special &lt;argspec&gt; <br/> keyword LARRAY is provided for dealing with them. It has <br/> a different syntax: it should be followed by a lisp type</p>

<p>Geometry Center		 Oct 22 1992				4</p>

<p>lisp(3)							 lisp(3)</p>

<p> <br/> identifier which specifies the type of the elements of the <br/> array and then	 by two addresses --- the address of an <br/> array and the address of an integer count. Upon entry to <br/> LDECLARE	 the count specifies	how many elements may be <br/> written into the array.	LDECLARE then modifies this num- <br/> ber to	indicate the number of entries actually parsed. <br/> For example:</p>
<p>	 LDEFINE(myfunc, ...) 	 { 	 float f[2]; 	 int fn = 2; 	 LDECLARE((&quot;myfunc&quot;, LEBGIN 		 LHOLD, LARRAY, f, &amp;fn, 		 LEND)); 	 /* at this point the value of fn has been modified to 		be the number of entries actually appearing in the 		list argument; and this number of values have been 		written into the array f. */ 	 ... 	 }</p>
<p> <br/> defines a function &quot;myfunc&quot; which takes a list of up to	2 <br/> floats as its	only argument.	 Valid calls to &quot;myfunc&quot; <br/> would be &quot;(myfunc ())&quot;, &quot;(myfunc (7))&quot;,	and &quot;(myfunc (7 <br/> 8))&quot;.</p>
<p> <br/> Note the use of LHOLD; this is necessary because otherwise <br/> the lisp system would attempt to evaluate the list as	a <br/> function call before passing it off to myfunc.</p>

<p>OPTIONAL ARGUMENTS <br/> Normally	 the lisp interpreter will generate (to stderr) a <br/> reasonable error message if a function	 is called with <br/> fewer arguments	 than were specified in LDECLARE. Some <br/> functions, however, may	 have some arguments	that are <br/> optional. You can define a function which takes optional <br/> arguments by putting the keyword LOPTIONAL after the last <br/> required	 argument in the LDECLARE call. Any arguments <br/> specified in the list after that are considered	optional; <br/> the interpreter doesn't complain if they are not supplied. <br/> Note that all optional	arguments must	 come after all <br/> required arguments.</p>
<p> <br/> Normally	 excess	 arguments also elicit an error message. <br/> The LREST keyword allows control over this situation. If <br/> LREST is followed by	a pointer to an LList * variable, <br/> then trailing arguments	 are parsed, evaluated (unless <br/> LHOLD was used), and	the list of them is stored in the <br/> given variable.	(Note that the value is an LList, not an <br/> LObject of type LLIST -- if there are no excess arguments, <br/> the value is NULL, not an empty LLIST.)	If LREST is fol- <br/> lowed by a NULL pointer, excess arguments are silently</p>

<p>Geometry Center		 Oct 22 1992				5</p>

<p>lisp(3)							 lisp(3)</p>

<p> <br/> ignored.	 LREST might be useful when a function's argument <br/> types are not known. It's not necessary to specify LEND <br/> after LREST.</p>

<p>LISP OBJECTS <br/> The basic data type of the lisp interpreter is	the lisp <br/> object;	it is	represented by an LObject pointer, which <br/> points to an opaque data	 structure. The functions for <br/> manipulating lisp objects (i.e. the object's methods) are:</p>
<p>	 LNew(): creates a new lisp object of the given type with 	 the given value.	 The &quot;type&quot; argument is one of the 	 values LSTRING or LLIST, or a type pointer defining 	 a custom object type (see CUSTOM OBJECT TYPES 	 below). 	 LRefIncr(): increments the reference count of a lisp 	 object.	The lisp interpreter uses the convention 	 that when a procedure returns a lisp object, the 	 caller owns the object and thus has responsibility 	 for freeing it.	LRefIncr() can be used to increment 	 the reference count of an existing object about to 	 be returned. New objects created by LNew() have 	 their reference count initialized to 1 and hence do not need to be LRefIncr()'ed. 	 LRefDecr(): decrements the reference count of a lisp 	 object.	This should probably not be called by 	 application programs; it is used internally. 	 LWrite(): writes a formatted string representation of a 	 lisp object to a stream. 	 LFree(): free the space assoicated with a lisp object 	 LCopy(): construct a copy of a lisp object</p>

<p>CUSTOM OBJECT TYPES <br/> In addition to the predefined lisp object types	 you may <br/> define your own custom types. This is done by construct- <br/> ing a structure containing various function pointers for <br/> manipulating objects of your	new type. The address of <br/> this structure is then the type identifier for this type <br/> and may	 be used in LDECLARE &lt;argspec&gt;'s and in LNew() <br/> calls. (The type names LINT,	 LSTRING and the other <br/> builtin	types are actually pointers to predefined struc- <br/> tures.)	The structure is of type LType as defined in <br/> lisp.h:</p>
<p> <br/> struct LType {</p>
<p>	 /* name of type */ 	 char *name;</p>
<p>	 /* size of corresponding C type */ 	 int size;</p>

<p>Geometry Center		 Oct 22 1992				6</p>

<p>lisp(3)							 lisp(3)</p>

<p>	 /* extract cell value from obj */ 	 int (*fromobj)(/* LObject *obj, void *x */);</p>
<p>	 /* create a new LObject of this type */ 	 LObject *(*toobj)(/* void *x */);</p>
<p>	 /* free a cell of this type */ 	 void (*free)(/* void *x */);</p>
<p>	 /* write a cell value to a stream */ 	 void (*write)(/* FILE *fp, void *x */);</p>
<p>	 /* test equality of two cells of this type */ 	 int (*match)(/* void *a, void *b */);</p>
<p>	 /* pull a cell value from a va_list */ 	 void (*pull)(/* va_list *a_list, void *x */);</p>
<p>	 /* parse an object of this type */ 	 LObject *(*parse)(/* Lake *lake */);</p>
<p>	 /* magic number; always set to LTypeMagic */ 	 int magic;</p>
<p> <br/> };</p>
<p> <br/> The void * pointers in the above point to objects of the <br/> type you are defining. For examples of how to define new <br/> types see the code in lisp.c that defines the string and <br/> list types. See also the file	 TYPES.DOC in	the lisp <br/> source code directory for further details.</p>

<p>LISTS <br/> The LList pointer is	used to refer to objects of type <br/> LLIST, which implement a linked list. The operations on <br/> these objects are LListNew(), LListLength(), LListEntry(), <br/> LListAppend(), LListCopy(), and	LListFree(). These are <br/> mostly used internally by the lisp system but are avail- <br/> able for outside use. Maybe I'll write more documentation <br/> for them later if it seems necessary.</p>

<p>LAKES The Lake structure is a generalization of an input stream. <br/> It contains three members: an input FILE	 pointer <br/> (&quot;streamin&quot;), an output FILE pointer (&quot;streamout&quot;), and an <br/> arbitrary pointer (&quot;river&quot;). The input	FILE pointer is <br/> required; the lisp interpreter assumes that every lake has <br/> a valid input file pointer. The output	FILE pointer is <br/> required	 if you do any operations that result in the <br/> intepreter producing any output.	 The third pointer may <br/> point to whatever you want. The lisp interpreter itself <br/> does not directly refer to this pointer.	 It may	 be used <br/> by the	parser	that you supply when defining a new lisp</p>

<p>Geometry Center		 Oct 22 1992				7</p>

<p>lisp(3)							 lisp(3)</p>

<p> <br/> object type.</p>
<p> <br/> The term &quot;Lake&quot; is supposed to connote something more gen- <br/> eral than a stream; it also seemed particularly appropri- <br/> ate since this interpreter was written	in the	 City of <br/> Lakes.</p>

<p>HIDDEN LAKE ARGUMENTS AND OTHER WET THINGS <br/> This section is X rated. Don't read it unless you are <br/> really serious.</p>

<p> <br/> The lisp interpreter works by first parsing (LSexpr()) an <br/> expression then	 evaluating it	 (LEval()). The LDECLARE <br/> macro is a mechanism which allows both	the syntax (for <br/> parsing)	 and the semantics (for evaluation) of an expres- <br/> sion to be specified in the same convenient place --- at <br/> the top	 of the C function which implements the function. <br/> The call syntax of all such C functions is</p>
<p>	 LObject *func(Lake *lake, LList *args)</p>
<p> <br/> When parsing a call to the corresponding lisp	function, <br/> LSexpr()	 calls func with that lake pointer, and with args <br/> pointing to the head of the list in the parse tree corre- <br/> sponding to this function call.	LDECLARE parses the argu- <br/> ments in the call (by reading them from the lake) and <br/> appends	them to this list. (Note: the head of this list <br/> is the function itself,	so the	 first	argument becomes <br/> entry #2 in the list.)</p>

<p> <br/> When evaluating the function call, LEval() calls func with <br/> lake=NULL and with args pointing to the	 call's	 argument <br/> list. (In this case the first entry of the list is the <br/> first argument.)	 LDECLARE then converts the arguments in <br/> the list into the appropriate C data types, writing their <br/> values into the addresses in the &lt;argspec&gt;s.</p>

<p> <br/> One side-effect of using lake=NULL as the signal to evalu- <br/> ate rather than to parse is that the value of the lake <br/> pointer is not available at evaluation time. Some func- <br/> tions, however,	 may want to do something with the lake <br/> they were parsed from. For example, the	&quot;write&quot;	 function <br/> in geomview writes data to the output stream associated <br/> with its input stream. (In geomview these streams are all <br/> stored in a general &quot;Pool&quot; structure which is retained as <br/> the &quot;river&quot; member of the lake.)	 The special token LLAKE <br/> may be	used to cause the lake pointer to be saved in the <br/> args list at parse time and written into a variable at <br/> evaluation time. It is used	 exactly like	the other</p>

<p>Geometry Center		 Oct 22 1992				8</p>

<p>lisp(3)							 lisp(3)</p>

<p> <br/> (scalar) argument keywords:</p>
<p>	 LObject *func(Lake *lake, LList *args) 	 Lake *mylake; 	 LDECLARE((&quot;myfunc&quot;, LBEGIN 		 LARG_LAKE, &amp;mylake, 		 ... 		 LARG_END));</p>
<p> <br/> At evaluation time LDECLARE will set mylake to	have the <br/> value that lake had at parse time. This looks just like a <br/> specification for an argument to the lisp function but it <br/> is not	--- it is just a way to tell LDECLARE to remember <br/> the lake pointer between parse- and evaluation-time.</p>

<p>BUGS <br/> The documentation is incomplete.</p>

<p>AUTHOR <br/> The lisp interpreter was written mostly by Mark	 Phillips <br/> with lots of input and moral support from Stuart Levy and <br/> Tamara Munzner.</p>

<p>Geometry Center		 Oct 22 1992				9</p>
