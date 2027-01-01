---
title: "expatapi(3)"
name: "expatapi"
section: "3"
letter: "e"
url: "/docs/linux/man/3-expatapi/"
description: "CheckExpatParserObj, CHandlerSetInstall, CHandlerSetRemove, CHandlerSetCreate, CHandlerSetGetUserData, GetExpatInfo – Functions to create, install and remove expat parser object extensions."
---

<p>CheckExpatParserObj, CHandlerSetInstall, CHandlerSetRemove, CHandlerSetCreate, CHandlerSetGetUserData, GetExpatInfo – Functions to create, install and remove expat parser object extensions.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tclexpat.h&gt;
int 
CheckExpatParserObj (interp, nameObj)  
int
CHandlerSetInstall (interp, expatObj, handlerSet)
int 
CHandlerSetRemove (interp, expatObj, handlerSetName)
CHandlerSet*
CHandlerSetCreate (handlerSetName)
CHandlerSet*
CHandlerSetGet (interp, expatObj, handlerSetName)
void*
CHandlerSetGetUserData (interp, expatObj, handlerSetName)
TclGenExpatInfo*
GetExpatInfo (interp, expatObj)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp	<i>*interp</i>	(in)</dt> 
<dd>Interpreter with the expat parser object.</dd> 
<dt>Tcl_Obj	<i>*expatObj</i>	(in)</dt> 
<dd>A Tcl Object containing the command name of the expat parser object to be queried or modified.</dd> 
<dt>char	<i>*handlerSetName</i>	(in)</dt> 
<dd>Identifier of the handler set.</dd> 
<dt>CHandlerSet	<i>*handlerSet</i>	(in)</dt> 
<dd>Pointer to a C handler set.</dd>
</dl><p>Tcl_Obj	<i>*nameObj</i> A Tcl Object containing the name of a expat parser object</p>
 <h2>DESCRIPTION</h2>
<p>The functions described in this manual allows one to add C level coded event handler to an tDOM Tcl expat parser objects. A tDOM Tcl expat parser object is able to have several Tcl scripts and C functions associated with a specific event. If the event occurs, first the Tcl scripts then the C functions associated with the event are called in turn.</p>
<p>A tDOM Tcl expat parser extension is an ordinary Tcl extension and loaded like every other Tcl extension. It must install at least one new Tcl Level command, that manipulates a tDOM Tcl expat parser object.</p>
<p>A C level handler set is a data structure like this:</p> <pre>typedef struct CHandlerSet {
    struct CHandlerSet *nextHandlerSet;
    char *name;                     /* refname of the handler set */
    int ignoreWhiteCDATAs;          /* ignore 'white' CDATA sections */
    void *userData;                 /* Handler set specific Data Structure;
                                       the C handler set extension has to
                                       malloc the needed structure in his
                                       init func and has to provide a
                                       cleanup func (to free it). */
    CHandlerSet_userDataReset        resetProc;
    CHandlerSet_userDataFree         freeProc;
    /* C func for element start */
    XML_StartElementHandler          elementstartcommand;
    /* C func for element end */
    XML_EndElementHandler            elementendcommand;
    /* C func for character data */
    XML_CharacterDataHandler         datacommand;
    /* C func for namespace decl start */
    XML_StartNamespaceDeclHandler    startnsdeclcommand;
    /* C func for namespace decl end */
    XML_EndNamespaceDeclHandler      endnsdeclcommand;
    /* C func for processing instruction */
    XML_ProcessingInstructionHandler picommand;
    /* C func for default data */
    XML_DefaultHandler               defaultcommand;
    /* C func for unparsed entity declaration */
    XML_NotationDeclHandler          notationcommand;
    /* C func for external entity */
    XML_ExternalEntityRefHandler     externalentitycommand;
    /* C func for unknown encoding */
    XML_UnknownEncodingHandler       unknownencodingcommand;
    /* C func for comments */
    XML_CommentHandler               commentCommand;
    /* C func for &quot;not standalone&quot; docs */
    XML_NotStandaloneHandler         notStandaloneCommand;
    /* C func for CDATA section start */
    XML_StartCdataSectionHandler     startCdataSectionCommand;
    /* C func for CDATA section end */
    XML_EndCdataSectionHandler       endCdataSectionCommand;
    /* C func for !ELEMENT decl's */
    XML_ElementDeclHandler           elementDeclCommand;
    /* C func for !ATTLIST decl's */
    XML_AttlistDeclHandler           attlistDeclCommand;
    /* C func for !DOCTYPE decl's */
    XML_StartDoctypeDeclHandler      startDoctypeDeclCommand;
    /* C func for !DOCTYPE decl ends */
    XML_EndDoctypeDeclHandler        endDoctypeDeclCommand;
    /* C func for !ENTITY decls's */
    XML_EntityDeclHandler            entityDeclCommand;
} CHandlerSet;
</pre> <p>The types and the arguments of the event functions (XML_*) are exactly the same like the expat lib handler functions and described in detail in expat.h, see there. The extension has only to provided the handler functions needed; it's perfectly OK to leave unused handler slots as the are (they are initialized to NULL by CHandlerSetCreate).</p>
<p>The <i>name</i> of this structure is used to identify the handler set.</p>
<p>If the flag <i>ignoreWhiteCDATAs</i> is set, element content which contain only whitespace isn't reported with the datacommand.</p>
<p>The <i>userData</i> element points to the handler set specific data. The event handler functions are called with this pointer as userData argument.</p>
<p><i>resetProc</i> and <i>freeProc</i> must have arguments that match the type</p> <pre>void (Tcl_Interp *interp, void *userData)</pre> <p><i>resetProc</i> is called in case the parser is reset with <b>&lt;parserObj&gt; reset</b> and should do any necessary cleanup and reinitializing to prepare the C handler set for a new XML document. The <i>freeProc</i> is called, if the parser is deleted and should do memory cleanup etc.</p>
<p><i>CHandlerSetCreate</i> create a C handler set, gives it the name <i>name</i> and initializes any other element with NULL.</p>
<p><i>CHandlerSetInstall</i> adds the <i>handlerSet</i> to the parser <i>expatObj</i>. The parser has to be a tDOM Tcl expat parser object in the interpreter <i>interp</i>. The name of the C handler set has to be unique for the parser. Returns 0 in case of success. Returns 1 if <i>expatObj</i> isn't a parser object in the interpreter <i>interp</i>. Returns 2 if this parser has already a C handler set with the handlerSet name.</p>
<p><i>CHandlerSetRemove</i> removes the C handler set referenced by the <i>handlerSetName</i> from the parser <i>expatObj</i>. The parser has to be a tDOM Tcl expat parser object in the interpreter <i>interp</i>. <i>CHandlerSetRemove</i> calls the freeProc function of the C handler set structure, removes the handler set from the C handler set list and frees the handler structure. Returns 0 in case of success. Returns 1 if <i>expatObj</i> isn't a parser object in the interpreter <i>interp</i>. Returns 2 if this parser hasn't a C handler set named <i>handlerSetName</i>.</p>
<p><i>CheckExpatParserObj</i> returns 1, if <i>nameObj</i> is a tDOM Tcl expat parser object in the interpreter <i>interp</i>, otherwise it returns 0. Example:</p> <pre>int
TclExampleObjCmd(dummy, interp, objc, objv)
     ClientData dummy;
     Tcl_Interp *interp;
     int objc;
     Tcl_Obj *const objv[];
{
    char          *method;
    CHandlerSet   *handlerSet;
    int            methodIndex, result;
    simpleCounter *counter;
    
    static char *exampleMethods[] = {
        &quot;enable&quot;, &quot;getresult&quot;, &quot;remove&quot;,
        NULL
    };
    enum exampleMethod {
        m_enable, m_getresult, m_remove
    };
    if (objc != 3) {
        Tcl_WrongNumArgs (interp, 1, objv, example_usage);
        return TCL_ERROR;
    }
    if (!CheckExpatParserObj (interp, objv[1])) {
        Tcl_SetResult (interp, &quot;First argument has to be a expat parser object&quot;, NULL);
        return TCL_ERROR;
    }
    /* ... */
</pre> <p><i>CHandlerSetGet</i> returns a pointer to the C handler Set referenced by the name <i>handlerSetName</i> of the parser object <i>expatObj</i>. <i>expatObj</i> has to be an expat parser object in the interpreter <i>interp</i>. Returns NULL in case of error.</p>
<p><i>CHandlerSetGetUserData</i> returns a pointer to the userData of the C handler set referenced by the name <i>handlerSetName</i> of the parser object <i>expatObj</i>. <i>expatObj</i> has to be an expat parser object in the interpreter <i>interp</i>. Returns NULL in case of error.</p>
<p><i>GetExpatInfo</i> Is a helper function that returns a pointer to the TclGenExpatInfo structure of the tDOM Tcl expat parser object <i>expatObj</i>. The <i>expatObj</i> has to be a tDOM Tcl expat parser object in the interpreter <i>interp</i>. This is most useful, to set the application status of the parser object.</p>
<p>See the simple but full functionally example in the extensions/example dir or the more complex example tnc in the extensions/tnc dir (a simple DTD validation extension).</p> <h2>SEE ALSO</h2>
<p>expat</p> <h2>KEYWORDS</h2>
<p>C handler set</p>
