---

title: "kwallet-query(1)"
name: "kwallet-query"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kwallet-query/"
description: "kwallet-query – KDE Wallet command-line manipulation tool"
---

<p>kwallet-query – KDE Wallet command-line manipulation tool</p> <h2>SYNOPSIS</h2>
<pre><code>kwallet-query OPTIONS wallet</code></pre><h2>DESCRIPTION</h2>
<p><b>kwallet-query</b> comes in handy when shell scripts need to read or update the KDE Wallet. It works by manipulating the entries displayed in the <b>KDE</b><b> Wallet Manager</b> utility. It’s only parameter is the <i>wallet</i>name the tool should read or update. The operation mode is specified by the options.</p> <h2>OPTIONS</h2>
<p><b>-h,--help</b></p>
<p>Display a short help message.</p>
<p><b>-l,--list-entries</b></p>
<p>List password entries. These are the folder names displayed in the <b>KDE</b><b> Wallet Manager</b> utility. If the <b>-f</b> option is given, this will only display the subfolders of the specified folder.</p>
<p><b>-r,--read-password</b> <i>Entry</i></p>
<p>Read the contents of the given <i>Entry</i> from the <b>Folder</b>section of the <i>wallet</i> and output it on the standard output. Maps are exported as JSON object.</p>
<p><b>-w,--write-password</b> <i>Entry</i></p>
<p>Write secrets to the given <i>Entry</i> under the <b>Folder</b> section of the given <i>wallet</i>. The secrets are read from the standard input. Maps take in input a well-formed JSON object. <b>IMPORTANT</b> previous wallet entry value will be overwritten by this option, so be careful when using it!</p>
<p><b>-f,--folder</b> <i>Folder</i></p>
<p>Set the <i>wallet</i> folder to <i>Folder</i> value. By default <b>Passwords</b> is used.</p>
<p><b>-v,--verbose</b></p>
<p>Output more information when performing the operation, to help debugging.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success.</p>
<p><b>1</b></p>
<p>The wallet <i>wallet</i> was not found.</p>
<p><b>2</b></p>
<p>The wallet <i>wallet</i> could not be opened. For example, that would be an indication of a bad password entry or some other problem with the KDE Wallet system.</p>
<p><b>3</b></p>
<p>The <b>Folder</b> section was not found inside the wallet <i>wallet</i>. Perhaps the wallet file is corrupt?</p>
<p><b>4</b></p>
<p>The read or write operation has failed for some reason.</p> <h2>BUGS</h2>
<p>Please report all bugs on the KDE bug reporting website: bugs.kde.org. Be sure to select “kwallet-query” when submitting your bug-report.</p> <h2>AUTHOR</h2>
<p><b>kwallet-query</b> was originally written by Valentin Rusu and is part of KDE.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015 Valentin Rusu. Free use of this software is granted under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p><b>Valentin Rusu</b> &lt;kde@rusu.info&gt;</p>
<p>Original author</p>
