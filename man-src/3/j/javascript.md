---
title: "javascript(3)"
name: "javascript"
section: "3"
letter: "j"
url: "/docs/linux/man/3-javascript/"
description: "javascript – Procedures to generate HTML and Java Script structures."
---

<p>javascript – Procedures to generate HTML and Java Script structures.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require javascript ?1.0.3?</p><p>::javascript::makeSelectorWidget id leftLabel leftValueList rightLabel rightValueList rightNameList ?length? ?minWidth?</p><p>::javascript::makeSubmitButton name value</p><p>::javascript::makeProtectedSubmitButton name value msg</p><p>::javascript::makeMasterButton master value slavePattern boolean</p><p>::javascript::makeParentCheckbox parentName childName</p><p>::javascript::makeChildCheckbox parentName childName</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>::javascript</b> package provides commands that generate HTML and Java Script code. These commands typically return an HTML string as their result. In particular, they do not output their result to <b>stdout</b>.</p>
<dl> 
<dt><b>::javascript::makeSelectorWidget</b> <i>id leftLabel leftValueList rightLabel rightValueList rightNameList</i> ?<i>length</i>? ?<i>minWidth</i>?</dt> 
<dd>Construct HTML code to create a dual-multi-selection megawidget. This megawidget consists of two side-by-side multi-selection boxes separated by a left arrow and a right arrow button. The right arrow button moves all items selected in the left box to the right box. The left arrow button moves all items selected in the right box to the left box. The <i>id</i> argument is the suffix of all HTML objects in this megawidget. The <i>leftLabel</i> argument is the text that appears above the left selection box. The <i>leftValueList</i> argument is the values of items in the left selection box. The <i>leftNameList</i> argument is the names to appear in the left selection box. The <i>rightLabel</i> argument is the text that appears above the right selection box. The <i>rightValueList</i> argument is the values of items in the right selection box. The <i>rightNameList</i> argument is the names to appear in the right selection box. The <i>length</i> argument (optional) determines the number of elts to show before adding a vertical scrollbar; it defaults to 8. The <i>minWidth</i> argument (optional) is the number of spaces to determine the minimum box width; it defaults to 32.</dd> 
<dt><b>::javascript::makeSubmitButton</b> <i>name value</i></dt> 
<dd>Create an HTML submit button that resets a hidden field for each registered multi-selection box. The <i>name</i> argument is the name of the HTML button object to create. The <i>value</i> argument is the label of the HTML button object to create.</dd> 
<dt><b>::javascript::makeProtectedSubmitButton</b> <i>name value msg</i></dt> 
<dd>Create an HTML submit button that prompts the user with a continue/cancel shutdown warning before the form is submitted. The <i>name</i> argument is the name of the HTML button object to create. The <i>value</i> argument is the label of the HTML button object to create. The <i>msg</i> argument is the message to display when the button is pressed.</dd> 
<dt><b>::javascript::makeMasterButton</b> <i>master value slavePattern boolean</i></dt> 
<dd>Create an HTML button that sets its slave checkboxs to the boolean value. The <i>master</i> argument is the name of the child's parent html checkbox object. The <i>value</i> argument is the value of the master. The <i>slaves</i> argument is the name of child html checkbox object to create. The <i>boolean</i> argument is the java script boolean value that will be given to all the slaves; it must be &quot;true&quot; or &quot;false&quot;.</dd> 
<dt><b>::javascript::makeParentCheckbox</b> <i>parentName childName</i></dt> 
<dd>Create an HTML checkbox and tie its value to that of its child checkbox. If the parent is unchecked, the child is automatically unchecked. The <i>parentName</i> argument is the name of parent html checkbox object to create. The <i>childName</i> argument is the name of the parent's child html checkbox object.</dd> 
<dt><b>::javascript::makeChildCheckbox</b> <i>parentName childName</i></dt> 
<dd>Create an HTML checkbox and tie its value to that of its parent checkbox. If the child is checked, the parent is automatically checked. The <i>parentName</i> argument is the name of the child's parent html checkbox object. The <i>childName</i> argument is the name of child html checkbox object to create.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>javascript</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>html, ncgi</p> <h2>KEYWORDS</h2>
<p>checkbox, html, javascript, selectionbox, submitbutton</p> <h2>CATEGORY</h2>
<p>CGI programming</p>
