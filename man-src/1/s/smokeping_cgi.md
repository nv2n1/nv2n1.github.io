---

title: "smokeping_cgi(1)"
name: "smokeping_cgi"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smokeping_cgi/"
description: "smokeping_cgi – SmokePing webfrontend"
---

<p>smokeping_cgi – SmokePing webfrontend</p> <h2>OVERVIEW</h2>
<p>This script acts as a 'website' for your SmokePing monitoring operation. It presents the targets you are looking at in a tree structure and draws graphs as they are required by people looking at the pages.</p> <h2>DESCRIPTION</h2>
<p>To get <b>smokeping_cgi</b> going, you need a webserver which allows you to run CGI or better FastCGI scripts. The system must be setup so that the cgi process is allowed to write to the image caching area as defined in the config file.</p>
<p>This script runs fine as a normal CGI, <b>BUT</b> it will appear to be very slow, because it does a lot of things when starting up. So if the script has to be started a fresh on every click, this is both slow and a tough thing for your webserver. I therefore strongly recommend using FastCGI.</p>
<p>Please refer to the installation document for detailed setup instructions.</p> <h2>SETUP</h2>
<p>There is a sample <i>htdocs</i> directory in your smokeping installation root. Copy its content to the place where your webserver expects its files. The fcgi script shows the preferred method for running smokeping. You can also run smokeping as a cgi. But make sure to still use the wrapper as exposing ARGV to the webserver represents a security vulnerability you may rather not want to deal with.</p>
<p>Adjust the paths in the script and you should be ready to go.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-smokeping_config/">smokeping_config</a></b>(5), <b><a href="/docs/linux/man/1-smokeping/">smokeping</a></b>(1), <b><a href="/docs/linux/man/7-smokeping_install/">smokeping_install</a></b>(7), <b><a href="/docs/linux/man/7-smokeping_upgrade/">smokeping_upgrade</a></b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011 by Tobias Oetiker. All right reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
