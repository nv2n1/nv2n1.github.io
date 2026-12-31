---

title: "xcutsel(1)"
name: "xcutsel"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xcutsel/"
description: "xcutsel – interchange between cut buffer and selection"
---

<p>xcutsel – interchange between cut buffer and selection</p> <h2>SYNOPSIS</h2>
<pre><code>xcutsel [ -toolkitoption ...] [-selection selection] [-cutbuffer number]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xcutsel</i> program is used to copy the current selection into a cut buffer and to make a selection that contains the current contents of the cut buffer. It acts as a bridge between applications that don't support selections and those that do.</p>
<p>By default, <i>xcutsel</i> will use the selection named PRIMARY and the cut buffer CUT_BUFFER0. Either or both of these can be overridden by command line arguments or by resources.</p>
<p>An <i>xcutsel</i> window has the following buttons:</p>
<dl> 
<dt><i> quit</i></dt> 
<dd>When this button is pressed, <i>xcutsel</i> exits. Any selections held by <i>xcutsel</i> are automatically released.</dd> 
<dt><i> copy PRIMARY to 0</i></dt> 
<dd>When this button is pressed, <i>xcutsel</i> copies the current selection into the cut buffer.</dd> 
<dt><i> copy 0 to PRIMARY</i></dt> 
<dd>When this button is pressed, <i>xcutsel</i> converts the current contents of the cut buffer into the selection.</dd>
</dl>
<p>The button labels reflect the selection and cutbuffer selected by command line options or through the resource database.</p>
<p>When the ``copy 0 to PRIMARY'' button is activated, the button will remain inverted as long as <i>xcutsel</i> remains the owner of the selection. This serves to remind you which client owns the current selection. Note that the value of the selection remains constant; if the cutbuffer is changed, you must again activate the copy button to retrieve the new value when desired.</p> <h2>OPTIONS</h2>
<p><i>Xcutsel</i> accepts all of the standard X Toolkit command line options as well as the following:</p>
<dl> 
<dt><b>-selection <i>name</i></b></dt> 
<dd>This option specifies the name of the selection to use. The default is PRIMARY. The only supported abbreviations for this option are ``-select'', ``-sel'' and ``-s'', as the standard toolkit option ``-selectionTimeout'' has a similar name.</dd> 
<dt><b>-cutbuffer <i>number</i></b></dt> 
<dd>This option specifies the cut buffer to use. The default is cut buffer 0.</dd>
</dl> <h2>X DEFAULTS</h2>
<p>This program accepts all of the standard X Toolkit resource names and classes as well as:</p>
<dl> 
<dt><b>selection (<i>class</i><b> Selection)</b></b></dt> 
<dd>This resource specifies the name of the selection to use. The default is PRIMARY.</dd> 
<dt><b>cutBuffer (<b>class</b><b> CutBuffer)</b></b></dt> 
<dd>This resource specifies the number of the cut buffer to use. The default is 0.</dd>
</dl> <h2>WIDGET NAMES</h2>
<p>The following instance names may be used when user configuration of the labels in them is desired:</p>
<dl> 
<dt><b>sel-cut (<b>class</b><b> Command)</b></b></dt> 
<dd>This is the ``copy SELECTION to BUFFER'' button.</dd> 
<dt><b>cut-sel (<b>class</b><b> Command)</b></b></dt> 
<dd>This is the ``copy BUFFER to SELECTION'' button.</dd> 
<dt><b>quit (<b>class</b><b> Command)</b></b></dt> 
<dd>This is the ``quit'' button.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-x/">X</a>(7), <a href="/docs/linux/man/1-xclipboard/">xclipboard</a>(1), <a href="/docs/linux/man/1-xterm/">xterm</a>(1), text widget documentation, individual client documentation for how to make a selection.</p> <h2>BUGS</h2>
<p>There is no way to change the name of the selection or the number of the cut buffer while the program is running.</p> <h2>AUTHOR</h2>
<p>Ralph R. Swick, DEC/MIT Project Athena</p>
