---

title: "ctdbd(1)"
name: "ctdbd"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ctdbd/"
description: "ctdbd – The CTDB cluster daemon"
---

<p>ctdbd – The CTDB cluster daemon</p> <h2>SYNOPSIS</h2>
<pre><code>ctdbd [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>ctdbd is the main CTDB daemon.</p>
<p>See <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7) for an overview of CTDB.</p> <h2>GENERAL OPTIONS</h2>
<p>-i, --interactive</p>
<p>Enable interactive mode. This will make ctdbd run in the foreground and not detach from the terminal. In this mode ctdbd will log to stderr.</p><p>By default ctdbd will detach itself and run in the background as a daemon, logging to the configured destination.</p> <p>-?, --help</p>
<p>Display a summary of options.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ctdb/">ctdb</a></b>(1), <b><a href="/docs/linux/man/1-onnode/">onnode</a></b>(1), <b>ctdb.conf</b>(5), <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7), <b><a href="/docs/linux/man/7-ctdb-tunables/">ctdb-tunables</a></b>(7), <b>http://ctdb.samba.org/</b></p> <h2>AUTHOR</h2>
<p>This documentation was written by Ronnie Sahlberg, Amitay Isaacs, Martin Schwenke</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Andrew Tridgell, Ronnie Sahlberg <br/>
</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see <b>http://www.gnu.org/licenses</b>.</p>
