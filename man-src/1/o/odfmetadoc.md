---
title: "odfmetadoc(1)"
name: "odfmetadoc"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odfmetadoc/"
description: "odfmetadoc – Document properties management interface"
---

<p>odfmetadoc – Document properties management interface</p> <h2>SYNOPSIS</h2>
<pre><code>        odfmetadoc &lt;directory&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Simple graphical user interface allowing the user to get and set the metadata of the OpenDocument and OpenOffice.org files (ODT, ODP, ODS, SXW, SXI, SXC,...) in a given directory.</p>
<p>The list of the files is shown in the main window. Each time the user selects a file (by double-clic or OK button), another window appears, with some property fields: title, author, subject, description, keywords. The flat text content is shown in a read-only field. The user can update any property, or insert/delete any keyword. A double-click on a word in the text content field appends the word to the keword list. 'OK' saves the changes in the file.</p> <h2>LIMITS</h2>
<p>This script is provided as a demo and test tool, with a very basic user interface. There is no directory selection dialog box. Some file names with blank spaces and/or non-ASCII characters are not properly processed by the graphical user interface in some environments (even if the OODoc API does support the same character sets as the local Perl installation).</p> <h2>REQUIREMENTS</h2>
<p>Requires Tk and some Tk extensions (TK::Dialog, Tk::LabFrame, Tk::LabEntry)</p>
