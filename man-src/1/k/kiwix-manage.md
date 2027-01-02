---
title: "kiwix-manage(1)"
name: "kiwix-manage"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kiwix-manage/"
description: "kiwix-manage – Kiwix Library Manager"
---

<p>kiwix-manage – Kiwix Library Manager</p>
 <h2>SYNOPSIS</h2>
<dl> 
<dt><b>kiwix-manage</b> LIBRARY_PATH <b>add</b> ZIM_PATH ...</dt> 
 
<dt><b>kiwix-manage</b> LIBRARY_PATH <b>show</b> [ZIM_ID_1] [ZIM_ID_2] ...</dt> 
 
<dt><b>kiwix-manage</b> LIBRARY_PATH <b>remove</b> ZIM_ID_1 [ZIM_ID_2] ...</dt> 
 
<dt><b>kiwix-manage</b> --version</dt> 
 
<dt><b>kiwix-manage</b> --help</dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>kiwix-manage</b> is a command line tool for manipulating a Kiwix XML library.</p>
<p><b>kiwix-manage</b> allows to manage the entries of the Kiwix library. The library file is a flat XML file listing ZIM files with all necessary information like id, favicon, date, creator, description, filepath, title, url, etc.</p>
 <h2>ACTIONS</h2>
<dl> 
<dt><b>add</b></dt> 
<dd>Add <b>ZIM_FILE</b> to <b>LIBRARY_FILE</b>. Create the library file if necessary.  </dd> 
<dt><b>remove</b></dt> 
<dd>Remove the given <b>ZIM_ID</b> from <b>LIBRARY_FILE</b>. At least one <b>ZIM_ID</b> should be specified.  </dd> 
<dt><b>show</b></dt> 
<dd>Show given <b>ZIM_ID</b> from <b>LIBRARY_FILE</b>. If no <b>ZIM_ID</b> is given then all contents from <b>LIBRARY_FILE</b> are shown.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>Options to be used with the action <b>add</b>:</dt> 
 
<dt><b>--url=HTTP_URL</b></dt> 
<dd>Set the ZIM online HTTP(S) URL  </dd> 
<dt><b>--zimPathToSave=OTHER_FS_PATH</b></dt> 
<dd>Set an arbitrary ZIM filesystem path (instead of the ZIM_PATH)  </dd> 
<dt>Other options (to be used alone):</dt> 
 
<dt><b>--help | -h</b></dt> 
<dd>Display the kiwix-manage help  </dd> 
<dt><b>--version | -v</b></dt> 
<dd>Display the version of kiwix-manage and all dependences  </dd>
</dl> <h2>SEE ALSO</h2>
<p>kiwix-serve(1)</p>
 <h2>AUTHORS</h2>
<p>Kiwix team &lt;contact@kiwix.org&gt;</p>
