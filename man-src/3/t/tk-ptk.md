---
title: "Tk::pTk(3)"
name: "tk-ptk"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-ptk/"
description: "Tk2portableTk – how to make your Tk source portable to other interpreted languages."
---

<p>Tk2portableTk – how to make your Tk source portable to other interpreted languages.</p> <h2>Author</h2>
<p>Ilya Zakharevich &lt;ilya@math.ohio-state.edu&gt; has contributed most of this document. Many thanks.</p> <h2>DESCRIPTION</h2>
<p><b>PortableTk</b> is an attempt to make <b>Tk</b> useful from other languages. Currently tk4.0 runs under Perl using this approach. Below, <i>Lang</i> is the notation for an external language to which <b>PortableTk</b> glues <b>Tk</b> code.</p>
<p>The main problem with using the code developed for <b>TCL</b> with different languages is the absence of data types: almost anything is &quot;char*&quot;. It makes automatic translation hopeless. However, if you &quot;typedef&quot; several new symbols to be &quot;char*&quot;, you can still use your code in <b>TCL</b>, <i>and</i> it will make the automatic translation possible.</p>
<p>Another problem with the approach that &quot;everything is a string&quot; is impossibility to have a result that says &quot;NotApplicable&quot; without setting an error. Thus different <b>Tk</b> command return different string values that mean &quot;error happened&quot;, like &quot;&quot;, &quot; &quot; or &quot;??&quot;. Other languages can be more flexible, so in <b>portableTk</b> you should inform the compiler that what you want to return means &quot;error&quot; (see &quot;Setting variables&quot;).</p>
<p>Currently <b>PortableTk</b> uses several different approachs to simplify translation: several <b>TCL</b> functions that are especially dangerous to use are undefined, so you can easily find places that need to be updated to use Language-independent functions based on compiler warnings. Eventually a way to use these Language-independent functions under proper <b>TCL</b> will be also provided. The end of this document provides a starting point for such a project.</p> <h2>Structure of <b>pTk</b>, porting your code</h2>
<p><b>pTk</b>, that is a port of <b>Tk</b>, is very special with respect to porting of other code to <b>portableTk</b>. The problem is that currently there is very little hope to merge the modifications back into <b>Tk</b>, so a special strategy is needed to maintain this port. Do not use this strategy to port your own code.</p>
<p><b>pTk</b> is produced from <b>Tk</b> via a two-step process: first, some manual editing (the result is in the subdirectory &quot;mTk&quot;), and second, automatic conversion by the &quot;munge&quot; script (written in Perl). Thus the subdirectory &quot;pTk/mTk&quot; contains code with minimal possible difference from the virgin <b>Tk</b> code, so it is easier to <b><a href="/docs/linux/man/1-merge/">merge</a></b>(1) the differences between <b>Tk</b> versions into modified code.</p>
<p>It looks like the strategy for a portable code should be exactly opposite: starting from <b>TCL</b>-based code, apply &quot;munge&quot;, and then hand-edit the resulting code. Probably it is also possible to target your code to <b>portableTk</b> from scratch, since this will make it possible to run it under a lot of <i>Lang</i>uages.</p>
<p>The only reason anyone would like to look into contents of &quot;pTk/mTk&quot; directory is to find out which constructs are not supported by &quot;munge&quot;. On the other hand, &quot;pTk&quot; directory contains code that is conformant to <b>portableTk</b>, so you can look there to find example code.</p>
<p>&quot;munge&quot; is the script that converts most common <b>Tk</b> constructs to their &quot;portableTk&quot; equivalent. For your code to qualify, you should follow <b>Tk</b> conventions on indentation and names of variables, in particular, the array of arguments for the &quot;...CmdProc&quot; should be called &quot;argv&quot;.</p>
<p>For details on what &quot;munge&quot; can do, see &quot;Translation of some TCL functions&quot;.</p> <h2><b>PortableTk</b> API</h2> <h3>Checking what you are running under</h3>
<p><b>PortableTk</b> provides a symbol &quot;????&quot;. If this symbol is defined, your source is compiled with it.</p> <h3>New types of configuration options</h3>
<p><b>PortableTk</b> defines several new types of configuration options:</p>

<pre> TK_CONFIG_CALLBACK
 TK_CONFIG_LANGARG
 TK_CONFIG_SCALARVAR
 TK_CONFIG_HASHVAR
 TK_CONFIG_ARRAYVAR
 TK_CONFIG_IMAGE
</pre>
<p>You should use them instead of TK_CONFIG_STRING whenever appropriate. This allows your application to receive a direct representation of the corresponding resource instead of the string representation, if this is possible under given language.</p>
<p>???? It looks like &quot;TK_CONFIG_IMAGE&quot; and &quot;TK_CONFIG_SCALARVAR&quot; set variables of type &quot;char*&quot;.</p> <h3>Language data</h3>
<p>The following data types are defined:</p>
<dl> 
<dt>&quot;Tcl_Obj *&quot;</dt> 
<dd>is the main datatype of the language. This is a type that your C function gets pointers to for arguments when the corresponding <i>Lang</i> function is called. The corresponding config type is &quot;TK_CONFIG_LANGARG&quot;. <p>This is also a type that keeps information about contents of <i>Lang</i> variable.</p> </dd> 
<dt>&quot;Var&quot;</dt> 
<dd>Is a substitute for a &quot;char *&quot; that contains name of variable. In <i>Lang</i> it is an object that contains reference to another <i>Lang</i> variable.</dd> 
<dt>&quot;LangResultSave&quot;</dt> 
<dd>????</dd> 
<dt>&quot;LangCallback&quot;</dt> 
<dd>&quot;LangCallback*&quot; a substitute for a &quot;char *&quot; that contains command to call. The corresponding config type is &quot;TK_CONFIG_CALLBACK&quot;.</dd> 
<dt>&quot;LangFreeProc&quot;</dt> 
<dd>It is the type that the &quot;Lang_SplitList&quot; sets. Before you call it, declare  <pre>    Args *args;
    LangFreeProc *freeProc = NULL;
    ...
    code = Lang_SplitList(interp, value,
        &amp;argc, &amp;args, &amp;freeProc);
    </pre> <p>After you use the split values, call</p>  <pre>    if (args != NULL &amp;&amp; freeProc) (*freeProc)(argc,args);
    </pre> <p>It is not guaranteed that the &quot;args&quot; can survive deletion of &quot;value&quot;.</p> </dd>
</dl> <h3>Conversion</h3>
<p>The following macros and functions are used for conversion between strings and the additional types:</p>

<pre> LangCallback * LangMakeCallback(Tcl_Obj *)
 Tcl_Obj * LangCallbackArg(LangCallback *)
 char * LangString(Tcl_Obj *)
</pre>
<p>After you use the result of <b>LangCallbackArg()</b>, you should free it with &quot;freeProc&quot; &quot;LANG_DYNAMIC&quot; (it is not guaranteed that any change of &quot;Tcl_Obj *&quot; will not be reflected in &lt;LangCallback&gt;, so you cannot do LangSet...() in between, and you should reset it to &quot;NULL&quot; if you want to do any further assignments to this &quot;Tcl_Obj *&quot;).</p>
<p>The following function returns the &quot;Tcl_Obj *&quot; that is a reference to &quot;Var&quot;:</p>

<pre> Tcl_Obj * LangVarArg(Var)
</pre>
<p>???? It is very anti-intuitive, I hope the name is changed.</p>

<pre> int LangCmpCallback(LangCallback *a,Tcl_Obj * b)
</pre>
<p>(currently only a stub), and, at last,</p>

<pre> LangCallback * LangCopyCallback(LangCallback *)
</pre> <h3>Callbacks</h3>
<p>Above we have seen the new datatype &quot;LangCallback&quot; and the corresponding <i>Config option</i> &quot;TK_CONFIG_CALLBACK&quot;. The following functions are provided for manipulation of &quot;LangCallback&quot;s:</p>

<pre> void LangFreeCallback(LangCallback *)
 int LangDoCallback(Tcl_Interp *,LangCallback *,
        int result,int argc, char *format,...)
</pre>
<p>The argument &quot;format&quot; of &quot;LangDoCallback&quot; should contain a string that is suitable for &quot;sprintf&quot; with optional arguments of &quot;LangDoCallback&quot;. &quot;result&quot; should be false if result of callback is not needed.</p>

<pre> int LangMethodCall(Tcl_Interp *,Tcl_Obj *,char *method,
        int result,int argc,...)
</pre>
<p>????</p>
<p>Conceptually, &quot;LangCallback*&quot; is a substitute for ubiquitous &quot;char *&quot; in <b>TCL</b>. So you should use &quot;LangFreeCallback&quot; instead of &quot;ckfree&quot; or &quot;free&quot; if appropriate.</p> <h3>Setting variables</h3>
<pre> void LangFreeArg (Tcl_Obj *, Tcl_FreeProc *freeProc)
 Tcl_Obj *  LangCopyArg (Tcl_Obj *);
 void Tcl_AppendArg (Tcl_Interp *interp, Tcl_Obj *)
 void LangSetString(Tcl_Obj * *, char *s)
 void LangSetDefault(Tcl_Obj * *, char *s)
</pre>
<p>These two are equivalent unless s is an empty string. In this case &quot;LangSetDefault&quot; behaves like &quot;LangSetString&quot; with &quot;s==NULL&quot;, i.e., it sets the current value of the <i>Lang</i> variable to be false.</p>

<pre> void LangSetInt(Tcl_Obj * *,int)
 void LangSetDouble(Tcl_Obj * *,double)
</pre>
<p>The <i>Lang</i> functions separate uninitialized and initialized data comparing data with &quot;NULL&quot;. So the declaration for an &quot;Tcl_Obj *&quot; should look like</p>

<pre> Tcl_Obj * arg = NULL;
</pre>
<p>if you want to use this &quot;arg&quot; with the above functions. After you are done, you should use &quot;LangFreeArg&quot; with &quot;TCL_DYNAMIC&quot; as &quot;freeProc&quot;.</p> <h3>Language functions</h3>
<p>Use</p>
<dl> 
<dt>&quot;int LangNull(Tcl_Obj *)&quot;</dt> 
<dd>to check that an object is false;</dd> 
<dt>&quot;int LangStringMatch(char *string, Tcl_Obj * match)&quot;</dt> 
<dd>????</dd> 
<dt>&quot;void LangExit(int)&quot;</dt> 
<dd>to make a proper shutdown;</dd> 
<dt>&quot;int LangEval(Tcl_Interp *interp, char *cmd, int global)&quot;</dt> 
<dd>to call <i>Lang</i> &quot;eval&quot;;</dd> 
<dt>&quot;void Lang_SetErrorCode(Tcl_Interp *interp,char *code)&quot;</dt> 
 
<dt>&quot;char *Lang_GetErrorCode(Tcl_Interp *interp)&quot;</dt> 
 
<dt>&quot;char *Lang_GetErrorInfo(Tcl_Interp *interp)&quot;</dt> 
 
<dt>&quot;void LangCloseHandler(Tcl_Interp *interp,Tcl_Obj * arg,FILE *f,Lang_FileCloseProc *proc)&quot;</dt> 
<dd>currently stubs only;</dd> 
<dt>&quot;int LangSaveVar(Tcl_Interp *,Tcl_Obj * arg,Var *varPtr,int type)&quot;</dt> 
<dd>to save the structure &quot;arg&quot; into <i>Lang</i> variable *varPtr;</dd> 
<dt>&quot;void LangFreeVar(Var var)&quot;</dt> 
<dd>to free the result;</dd> 
<dt>&quot;int LangEventCallback(Tcl_Interp *,LangCallback *,XEvent *,KeySym)&quot;</dt> 
<dd>????</dd> 
<dt>&quot;int LangEventHook(int flags)&quot;</dt> 
 
<dt>&quot;void LangBadFile(int fd)&quot;</dt> 
 
<dt>&quot;int LangCmpConfig(char *spec, char *arg, size_t length)&quot;</dt> 
<dd>unsupported????;</dd> 
<dt>&quot;void Tcl_AppendArg (Tcl_Interp *interp, Tcl_Obj *)&quot;</dt> 

</dl>
<p>Another useful construction is</p>

<pre> Tcl_Obj * variable = LangFindVar(interp, Tk_Window tkwin, char *name);
</pre>
<p>After using the above function, you should call</p>

<pre> LangFreeVar(Var variable);
</pre>
<p>???? Note discrepancy in types!</p>
<p>If you want to find the value of a variable (of type &quot;Tcl_Obj *&quot;) given the variable name, use &quot;Tcl_GetVar(interp, varName, flags)&quot;. If you are interested in the string value of this variable, use &quot;LangString(Tcl_GetVar(...))&quot;.</p>
<p>To get a <b>C</b> array of &quot;Tcl_Obj *&quot; of length &quot;n&quot;, use</p>

<pre>    Tcl_Obj * *args = LangAllocVec(n);
    ...
    LangFreeVec(n,args);
</pre>
<p>You can set the values of the &quot;Tcl_Obj *&quot;s using &quot;LangSet...&quot; functions, and get string value using &quot;LangString&quot;.</p>
<p>If you want to merge an array of &quot;Tcl_Obj *&quot;s into one &quot;Tcl_Obj *&quot; (that will be an array variable), use</p>

<pre>    result = Tcl_Merge(listLength, list);
</pre> <h3>Translation of some TCL functions</h3>
<p>We mark items that can be dealt with by &quot;munge&quot; by <i>Autoconverted</i>.</p>
<dl> 
<dt>&quot;Tcl_AppendResult&quot;</dt> 
<dd>does not take &quot;(char*)NULL&quot;, but &quot;NULL&quot; as delimiter. <i>Autoconverted</i>.</dd> 
<dt>&quot;Tcl_CreateCommand&quot;, &quot;Tcl_DeleteCommand&quot;</dt> 
<dd>&quot;Tk_CreateWidget&quot;, &quot;Tk_DeleteWidget&quot;, the second argument is the window itself, not the pathname. <i>Autoconverted</i>.</dd> 
<dt>&quot;sprintf(interp-&gt;result, &quot;%d %d %d %d&quot;,...)&quot;</dt> 
<dd>&quot;Tcl_IntResults(interp,4,0,...)&quot;. <i>Autoconverted</i>.</dd> 
<dt>&quot;interp-&gt;result = &quot;1&quot;;&quot;</dt> 
<dd>&quot;Tcl_SetResult(interp,&quot;1&quot;, TCL_STATIC)&quot;. <i>Autoconverted</i>.</dd> 
<dt>Reading &quot;interp-&gt;result&quot;</dt> 
<dd>Tcl_GetResult(interp). <i>Autoconverted</i>.</dd> 
<dt>&quot;interp-&gt;result = Tk_PathName(textPtr-&gt;tkwin);&quot;</dt> 
<dd>&quot;Tk_WidgetResult(interp,textPtr-&gt;tkwin)&quot;. <i>Autoconverted</i>.</dd> 
<dt>Sequence &quot;Tcl_PrintDouble, Tcl_PrintDouble, ..., Tcl_AppendResult&quot;</dt> 
<dd>Use a single command  <pre> void Tcl_DoubleResults(Tcl_Interp *interp, int append,
        int argc,...);
    </pre> <p>&quot;append&quot; governs whether it is required to clear the result first.</p> <p>A similar command for &quot;int&quot; arguments is &quot;Tcl_IntResults&quot;.</p> </dd> 
<dt>&quot;Tcl_SplitList&quot;</dt> 
<dd>Use &quot;Lang_SplitList&quot; (see the description above).</dd>
</dl> <h2>Translation back to TCL</h2>
<p>To use your <b>portableTk</b> program with <b>TCL</b>, put</p>

<pre> #include &quot;ptcl.h&quot;
</pre>
<p><i>before</i> inclusion of &quot;tk.h&quot;, and link the resulting code with &quot;ptclGlue.c&quot;.</p>
<p>These files currently implement the following:</p>
<dl> 
<dt>Additional config types:</dt> 
<dd> <pre> TK_CONFIG_CALLBACK
 TK_CONFIG_LANGARG
 TK_CONFIG_SCALARVAR
 TK_CONFIG_HASHVAR
 TK_CONFIG_ARRAYVAR
 TK_CONFIG_IMAGE
    </pre> </dd> 
<dt>Types:</dt> 
<dd> <pre> Var, Tcl_Obj *, LangCallback, LangFreeProc.
    </pre> </dd> 
<dt>Functions and macros:</dt> 
<dd> <pre> Lang_SplitList, LangString, LangSetString, LangSetDefault,
 LangSetInt, LangSetDouble Tcl_ArgResult, LangCallbackArg,
 LangSaveVar, LangFreeVar,
 LangFreeSplitProc, LangFreeArg, Tcl_DoubleResults, Tcl_IntResults,
 LangDoCallback, Tk_WidgetResult, Tcl_CreateCommand,
 Tcl_DeleteCommand, Tcl_GetResult.
    </pre> </dd>
</dl>
<p>Current implementation contains enough to make it possible to compile &quot;mTk/tkText*.[ch]&quot; with the virgin <b>Tk</b>.</p> <h3>New types of events ????</h3>
<p>PortableTk defines following new types of events:</p>

<pre> TK_EVENTTYPE_NONE
 TK_EVENTTYPE_STRING
 TK_EVENTTYPE_NUMBER
 TK_EVENTTYPE_WINDOW
 TK_EVENTTYPE_ATOM
 TK_EVENTTYPE_DISPLAY
 TK_EVENTTYPE_DATA
</pre>
<p>and a function</p>

<pre> char * Tk_EventInfo(int letter,
            Tk_Window tkwin, XEvent *eventPtr,
            KeySym keySym, int *numPtr, int *isNum, int *type,
            int num_size, char *numStorage)
</pre> <h2>Checking for trouble</h2>
<p>If you start with working TCL code, you can start conversion using the above hints. Good indication that you are doing is OK is absence of &quot;sprintf&quot; and &quot;sscanf&quot; in your code (at least in the part that is working with interpreter).</p> <h2>Additional API</h2>
<p>What is described here is not included into base <b>portableTk</b> distribution. Currently it is coded in <b>TCL</b> and as Perl macros (core is coded as functions, so theoretically you can use the same object files with different interpreted languages).</p> <h3>&quot;ListFactory&quot;</h3>
<p>Dynamic arrays in <b>TCL</b> are used for two different purposes: to construct strings, and to construct lists. These two usages will have separate interfaces in other languages (since list is a different type from a string), so you should use a different interface in your code.</p>
<p>The type for construction of dynamic lists is &quot;ListFactory&quot;. The API below is a counterpart of the API for construction of dynamic lists in <b>TCL</b>:</p>

<pre> void ListFactoryInit(ListFactory *)
 void ListFactoryFinish(ListFactory *)
 void ListFactoryFree(ListFactory *)
 Tcl_Obj * * ListFactoryArg(ListFactory *)
 void ListFactoryAppend(ListFactory *, Tcl_Obj * *arg)
 void ListFactoryAppendCopy(ListFactory *, Tcl_Obj * *arg)
 ListFactory * ListFactoryNewLevel(ListFactory *)
 ListFactory * ListFactoryEndLevel(ListFactory *)
 void ListFactoryResult(Tcl_Interp *, ListFactory *)
</pre>
<p>The difference is that a call to &quot;ListFactoryFinish&quot; should precede the actual usage of the value of &quot;ListFactory&quot;, and there are two different ways to append an &quot;Tcl_Obj *&quot; to a &quot;ListFactory&quot;: <b>ListFactoryAppendCopy()</b> guarantees that the value of &quot;arg&quot; is copied to the list, but <b>ListFactoryAppend()</b> may append to the list a reference to the current value of &quot;arg&quot;. If you are not going to change the value of &quot;arg&quot; after appending, the call to ListFactoryAppend may be quicker.</p>
<p>As in <b>TCL</b>, the call to <b>ListFactoryFree()</b> does not free the &quot;ListFactory&quot;, only the objects it references.</p>
<p>The functions <b>ListFactoryNewLevel()</b> and <b>ListFactoryEndLevel()</b> return a pointer to a &quot;ListFactory&quot; to fill. The argument of <b>ListFactoryEndLevel()</b> cannot be used after a call to this function.</p> <h3>DStrings</h3>
<p>Production of strings are still supported in <b>portableTk</b>.</p> <h3>Accessing &quot;Tcl_Obj *&quot;s</h3>
<p>The following functions for getting a value of an &quot;Tcl_Obj *&quot; <i>may</i> be provided:</p>

<pre> double LangDouble(Tcl_Obj *)
 int LangInt(Tcl_Obj *)
 long LangLong(Tcl_Obj *)
 int LangIsList(Tcl_Obj * arg)
</pre>
<p>The function <b>LangIsList()</b> is supported only partially under <b>TCL</b>, since there is no data types. It checks whether there is a space inside the string &quot;arg&quot;.</p> <h3>Assigning numbers to &quot;Tcl_Obj *&quot;s</h3>
<p>While <b>LangSetDouble()</b> and <b>LangSetInt()</b> are supported ways to assign numbers to assign an integer value to a variable, for the sake of efficiency under <b>TCL</b> it is supposed that the destination of these commands was massaged before the call so it contains a long enough string to <b>sprintf()</b> the numbers inside it. If you are going to immediately use the resulting &quot;Tcl_Obj *&quot;, the best way to do this is to declare a buffer in the beginning of a block by</p>

<pre>   dArgBuffer;
</pre>
<p>and assign this buffer to the &quot;Tcl_Obj *&quot; by</p>

<pre>   void LangSetDefaultBuffer(Tcl_Obj * *)
</pre>
<p>You can also create the buffer(s) manually and assign them using</p>

<pre>   void LangSetBuffer(Tcl_Obj * *, char *)
</pre>
<p>This is the only choice if you need to assign numeric values to several &quot;Tcl_Obj *&quot;s simultaneously. The advantage of the first approach is that the above declarations can be made &quot;nop&quot;s in different languages.</p>
<p>Note that if you apply &quot;LangSetDefaultBuffer&quot; to an &quot;Tcl_Obj *&quot; that contains some value, you can create a leak if you do not free that &quot;Tcl_Obj *&quot; first. This is a non-problem in real languages, but can be a trouble in &quot;TCL&quot;, unless you use only the above API.</p> <h3>Creating new &quot;Tcl_Obj *&quot;s</h3>
<p>The API for creating a new &quot;Tcl_Obj *&quot; is</p>

<pre> void LangNewArg(Tcl_Obj * *, LangFreeProc *)
</pre>
<p>The API for creating a new &quot;Tcl_Obj *&quot; is absent. Just initialize &quot;Tcl_Obj *&quot; to be &quot;NULL&quot;, and apply one of &quot;LangSet...&quot; methods.</p>
<p>After you use this &quot;Tcl_Obj *&quot;, it should be freed thusly:</p>
<p>&quot;LangFreeArg(arg, freeProc)&quot;.</p> <h3>Evaluating a list</h3>
<p>Use</p>

<pre> int LangArgEval(Tcl_Interp *, Tcl_Obj * arg)
</pre>
<p>Here &quot;arg&quot; should be a list to evaluate, in particular, the first element should be a &quot;LangCallback&quot; massaged to be an &quot;Tcl_Obj *&quot;. The arguments can be send to the subroutine by reference or by value in different languages.</p> <h3>Getting result as &quot;Tcl_Obj *&quot;</h3>
<p>Use &quot;Tcl_ArgResult&quot;. It is not guaranteed that result survives this operation, so the &quot;Tcl_Obj *&quot; you get should be the only mean to access the data from this moment on. After you use this &quot;Tcl_Obj *&quot;, you should free it with &quot;freeProc&quot; &quot;LANG_DYNAMIC&quot; (you can do LangSet...() in between).</p>
