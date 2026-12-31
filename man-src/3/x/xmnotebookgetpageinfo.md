---
title: "xmnotebookgetpageinfo(3)"
name: "xmnotebookgetpageinfo"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmnotebookgetpageinfo/"
description: "XmNotebookGetPageInfo – A Notebook function that returns page information \"XmNotebookGetPageInfo\" \"Notebook functions\" \"XmNotebookGetPageInfo\""
---

<p><b>XmNotebookGetPageInfo</b> – A Notebook function that returns page information &quot;XmNotebookGetPageInfo&quot; &quot;Notebook functions&quot; &quot;XmNotebookGetPageInfo&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Notebook.h&gt;
XmNotebookPageStatus XmNotebookGetPageInfo(
Widget notebook,
int page_number,
XmNotebookPageInfo *page_info);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmNotebookGetPageInfo</b> returns status information for the specified Notebook page.</p>
<dl> 
<dt><i>notebook</i></dt> 
<dd>Specifies the Notebook widget.</dd> 
<dt><i>page_number</i></dt> 
<dd>Specifies the page number to be queried.</dd> 
<dt><i>page_info</i></dt> 
<dd>Points to the structure containing the page information. The structure has the following form:</dd>
</dl>

<pre>typedef struct
{
        int     <i>page_number</i>;
        Widget  <i>page_widget</i>;
        Widget  <i>status_area_widget</i>;
        Widget  <i>major_tab_widget</i>;
        Widget  <i>minor_tab_widget</i>;
} XmNotebookPageInfo;
<b></b>(<b>void</b>)</pre> <dl> 
<dt><i>page_number</i></dt> 
<dd>Specifies the <i>page_number</i> passed to the function.</dd> 
<dt><i>page_widget</i></dt> 
<dd>Specifies a child widget of the Notebook with a <b>XmNchildType</b> of <b>XmPAGE</b> and a <b>XmNpageNumber</b> equal to <i>page_number</i> if one exists; otherwise set to NULL.</dd> 
<dt><i>status_area_widget</i></dt> 
<dd>Specifies a child widget of the Notebook with a <b>XmNchildType</b> of <b>XmSTATUS_AREA</b> and a <b>XmNpageNumber</b> equal to <i>page_number</i> if one exists; otherwise set to NULL.</dd> 
<dt><i>major_tab_widget</i></dt> 
<dd>Specifies a child widget of the Notebook with a <b>XmNchildType</b> of <b>XmMAJOR_TAB</b> and the nearest <b>XmNpageNumber</b> equal to or less than <i>page_number</i> if one exists; otherwise set to NULL.</dd> 
<dt><i>minor_tab_widget</i></dt> 
<dd>Specifies a child widget of the Notebook with a <b>XmNchildType</b> of <b>XmMINOR_TAB</b> and the nearest <b>XmNpageNumber</b> equal to or less than <i>page_number</i> if one exists; otherwise set to NULL.</dd>
</dl> <p>For a complete definition of Notebook and its associated resources, see <b><a href="/docs/linux/man/3-xmnotebook/">XmNotebook</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns one of the following page status values:</p>
<dl> 
<dt><b>XmPAGE_FOUND</b></dt> 
<dd>The specified page was found.</dd> 
<dt><b>XmPAGE_INVALID</b></dt> 
<dd>The specified page number is out of the page number range.</dd> 
<dt><b>XmPAGE_EMPTY</b></dt> 
<dd>The specified page does not have a page widget.</dd> 
<dt><b>XmPAGE_DUPLICATED</b></dt> 
<dd>There is more than one page widget with the specified page number. The more recently managed page widget is used for the page information structure.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmnotebook/">XmNotebook</a></b>(3).</p>
