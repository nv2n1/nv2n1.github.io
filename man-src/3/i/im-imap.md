---
title: "IM::Imap(3)"
name: "im-imap"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-imap/"
description: "IM::Imap – IMAP handler"
---

<p>IM::Imap – IMAP handler</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::Imap;
 imap_open(auth, host, user, pass)
     return value:
          0: success
         -1: failure</code></pre><p>Other subroutines: imap_select imap_head imap_get imap_put imap_delete imap_get_msg imap_spec imap_range2set imap_folder_regname imap_scan_folder imap_open_folders imap_close_folders imap_get_handle imap_get_message imap_put_message imap_put_file imap_refile imap_delete_message</p><h2>DESCRIPTION</h2>
<p>The <i>IM::Imap</i> module handles IMAP.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>EXAMPLES</h2>
<pre>  my($rc, $HANDLE) = imap_open($auth, $host, $user, $pass);
  if ($rc &lt; 0) {
      exit 1;
  }
  imap_close($HANDLE);
</pre> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
