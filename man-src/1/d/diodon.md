---
title: "diodon(1)"
name: "diodon"
section: "1"
letter: "d"
url: "/docs/linux/man/1-diodon/"
description: "Diodon – GTK+ Clipboard Manager."
---

<p>Diodon – GTK+ Clipboard Manager.</p> <h2>SYNOPSIS</h2>
<pre><code>diodon [OPTIONS] [CHECKSUM]</code></pre><h2>DESCRIPTION</h2>
<p>Diodon is a lightweight clipboard manager for Linux written in Vala which &quot;aims to be the best integrated clipboard manager for the Gnome/GTK+ desktop&quot;. Diodon features include Ubuntu indicator, clipboard sync (primary selection and Ctrl+C / Ctrl+V clipboard) and a zeitgeist integration for an infinite clipboard history.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Show help options</dd> 
<dt>-v, --version</dt> 
<dd>Print version information</dd>
</dl> <h2>CHECKSUM</h2>
<p>Specific clipboard content are identified by their unique SHA-1 checksum. Calling uri clipboard:checksum will trigger Diodon to copy the specific content into clipboard.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>G_MESSAGES_DEBUG</dt> 
<dd>Set to <b>all</b> to enable debug messages.  </dd>
</dl>
