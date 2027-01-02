---
title: "smiGetFirstEvent(3)"
name: "smigetfirstevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smigetfirstevent/"
description: "smiGetEvent, smiGetFirstEvent, smiGetNextEvent – SMI identity information routines"
---

<p>smiGetEvent, smiGetFirstEvent, smiGetNextEvent – SMI identity information routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;smi.h&gt;
smiGetEvent(SmiClass *smiClassPtr,char*"name);
smiGetFirstEvent(SmiClass *smiClassPtr);
smiGetNextEvent(SmiEvent *smiEventPtr);
typedef struct SmiEvent {
    SmiIdentifier       name;
    SmiDecl             decl;
    SmiStatus           status;
    char                *description;
    char                *reference;
} SmiEvent;</code></pre><h2>DESCRIPTION</h2>
<p>These functions retrieve information on a SMIng event definition (SMIng).</p>
<p><b>smiGetEvent(SmiClass *smiClassPtr, char *name)</b> returns a pointer to <b>struct SmiEvent</b> for the event with the given <i>name</i> in the given class(<i>smiClassPtr</i>), or NULL if the event with the given name does not exist</p>
<p><b>smiGetFirstEvent(SmiClass *smiClassPtr)</b> and <b>smiGetNextEvent(SmiEvent *smiEventPtr)</b> are used to iterate through the events of the class given by <i>smiClassPtr</i>. They return a pointer to <b>struct SmiEvent</b> that represents an event or NULL if there are no events left in the class, or error has occurred.</p> <h2>FILES</h2>
<pre>${prefix}/include/smi.h    SMI library header file</pre> <h2>SEE ALSO</h2>
<p><b>libsmi</b>(3), <b>smi_module</b>(3), <b>smi_class</b>(3), <b>smi.h</b></p> <h2>AUTHOR</h2>
<p>(C) 2007 Kaloyan Kanev, Jacobs University, Germany &lt;k.kanev@jacobs-university.de&gt;</p>
