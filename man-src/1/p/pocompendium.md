---
title: "pocompendium(1)"
name: "pocompendium"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pocompendium/"
description: "pocompendium – Create a PO compendium from a directory of PO files."
---

<p>pocompendium – Create a PO compendium from a directory of PO files.</p> <h2>SYNOPSIS</h2>
<pre><code>pocompendium [options] output.po &lt;-d po-directory(ies)|po-file(s)&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Takes a directory of translated PO files and creates a single PO files called a PO compendium. This compendium can be used to review word choice conflicts or as input during a merge using <b>pomigrate</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--invert</b></dt> 
<dd>creates an inverse compendium with msgid and msgstr swapped</dd> 
<dt><b>-e</b>, <b>--errors</b></dt> 
<dd>only output message bundles that have conflicts</dd> 
<dt><b>-c</b>, <b>--correct</b></dt> 
<dd>only output message bundles that are correctly translated</dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>drops all strings to lowercase</dd> 
<dt><b>-st</b>, <b>-tilde</b>, <b>--strip-accel-amp</b></dt> 
<dd>remove all &amp; style accelerator markers</dd> 
<dt><b>-sa</b>, <b>-amp</b>, <b>--strip-accel-tilde</b></dt> 
<dd>remove all ~ style accelerator markers</dd> 
<dt><b>-su</b>, <b>--strip-accel-under</b></dt> 
<dd>remove all _ style accelerator markers</dd>
</dl> <h2>EXAMPLES</h2> <h3>Compendium creation</h3>
<p>create a compendium with all your translations to use as input during a message merge either when migrating an existing project or starting a new one.</p> <h3>Conflicting translations</h3>
<p>use <b>--errors</b> to find where you have translated an English string differently. Many times this is OK but often it will pick up subtle spelling mistakes or help you to migrate older translations to a newer choice of words.</p> <h3>Conflicting word choice</h3>
<p>use <b>--invert</b> and <b>--errors</b> to get a compendium file that show how you have used a translated word for different English words. You might have chosen a word that is valid for both of the English expressions but that in the context of computers would cause confusion for the user. You can now easily identify these words and make changes in the underlying translations.</p> <h2>Narrowing Results</h2>
<p>PO files treat slight changes in capitalisation, accelerator, punctuation and whitespace as different translations. In cases 2) and 3) above it is sometimes useful to remove the inconsistencies so that you can focus on the errors in translation not on shifts in capitals. To this end you can use the following: <b>--ignore-case</b>, <b>--strip-accel-amp</b>, <b>--strip-accel-tilde</b>, <b>--strip-accel-under</b>.</p> <h2>OPERATION</h2>
<p><b>pocompendium</b> makes use of the Gettext tool <b><a href="/docs/linux/man/1-msgcat/">msgcat</a></b>(1) to perform its task. It traverses the PO directories and cat's all found PO files into the single compendium output file. It then uses <b><a href="/docs/linux/man/1-msgattrib/">msgattrib</a></b>(1) to extract only certain messages, <b>msghack</b> to invert messages and <b><a href="/docs/linux/man/1-msgfilter/">msgfilter</a></b>(1) to convert messages to lowercase.</p> <h2>BUGS</h2>
<p>There are some absolute/relative path name issues.</p>
