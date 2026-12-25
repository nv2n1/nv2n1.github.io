---
title: "basic_ncsa_auth(8)"
name: "basic_ncsa_auth"
section: "8"
letter: "b"
url: "/docs/linux/man/8-basic_ncsa_auth/"
description: "basic_ncsa_auth – NCSA httpd-style password file authentication helper for Squid"
---

<p>basic_ncsa_auth – NCSA httpd-style password file authentication helper for Squid</p> <h2>SYNOPSIS</h2>
<pre><code>basic_ncsa_auth passwd file</code></pre><h2>DESCRIPTION</h2>
<p><b>basic_ncsa_auth</b> allows Squid to read and authenticate user and password information from an NCSA/Apache httpd-style password file when using basic HTTP authentication.</p>
<p>This password file can be manipulated using <b>htpasswd.</b></p>
<p>This authenticator accepts: <br/> * Blowfish - for passwords 72 characters or less in length. <br/> * SHA256 - with salting and magic strings. <br/> * SHA512 - with salting and magic strings. <br/> * MD5 - with optional salt and magic strings. <br/> * DES - for passwords 8 characters or less in length. NOTE: Blowfish and SHA algorithms require system-specific support.</p> <h2>OPTIONS</h2>
<p>The only parameter is the password file. It must have permissions to be read by the user that Squid is running as.</p> <h2>CONFIGURATION</h2>
<p><b>basic_ncsa_auth /etc/squid/squid.pass</b></p>
<p><b>basic_ncsa_auth</b> must have access to the password file to be executed.</p> <h2>KNOWN ISSUES</h2>
<p>DES functionality (used by htpasswd by default) silently truncates passwords to 8 characters. Allowing login with password values shorter than the one desired. This authenticator will reject login with long passwords when using DES.</p> <h2>AUTHOR</h2>
<p>This manual was written by <i>Amos Jeffries &lt;amosjeffries@squid-cache.org&gt;</i></p>
<p>Based on original documentation by <i>Rodrigo Rubira Branco &lt;rrbranco@br.ibm.com&gt;</i></p> <h2>COPYRIGHT</h2><p> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors <br/> * <br/> * Squid software is distributed under GPLv2+ license and includes <br/> * contributions from numerous individuals and organizations. <br/> * Please see the COPYING and CONTRIBUTORS files for details.</p>
<p>This file is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this file; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list</i> &lt;squid-users@lists.squid-cache.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org&gt;</i></p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list</i> &lt;squid-dev@lists.squid-cache.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-squid/">squid</a></b>(8), <b><a href="/docs/linux/man/1-htpasswd/">htpasswd</a></b>(1), <b><a href="/docs/linux/man/7-gpl/">GPL</a></b>(7), <br/> The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq <br/> The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>
