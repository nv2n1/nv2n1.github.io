---
title: "got-portable(7)"
name: "got-portable"
section: "7"
letter: "g"
url: "/docs/linux/man/7-got-portable/"
description: "got-portable – Notes relevant for the -portable version of Game of Trees"
---

<p><code>got-portable</code> – Notes relevant for the -portable version of Game of Trees</p> <h2>GOTWEBD WITH AN HTTP SERVER</h2>
<p>In order to make use of gotwebd(8) an HTTP server needs to be configured to send traffic to gotwebd(8). For the purposes of illustrating this, nginx(1) will be used.</p> <h3>Nginx Configuration</h3>
<p>Setting up nginx involves a server configuration similar to the following:</p> <pre>https {
	server {
		listen *:80;
		root /var/www/htdocs;

		location / {
			index index.html;
		}

		location /gotweb {
			include fastcgi_params;
			fastcgi_pass unix:/tmp/gotwebd.sock;
		}
	}
}</pre> <p>With this directive, port 80 is used. There is the location of “/” which is serving the page “index.html”.</p>
<p>The location “/gotweb” includes the fastcgi parameters (because gotwebd(8) is a FastCGI server, this must be included). Then, the rest of the requests are forwarded to gotwebd(8) over the defined unix domain socket. Note that the path to the socket must match what's defined in gotwebd.conf(5)</p> <h3>Gotwebd Configuration</h3>
<p>The following example config shows a bare-minimum example of how to ensure gotwebd(8) is listening on the appropriate port, and that the relevant parts from <a href="/docs/linux/man/8-nginx/">nginx</a>(8) are also referenced correctly. This is not meant as a complete tutorial for configuring gotwebd(8). For that, see: gotwebd(8) and gotwebd.conf(5).</p>
<p>Note the in-line comments explaining how and why gotwebd(8) is being configured in this way.</p> <pre># The &quot;www user&quot; line should match the user that's running nginx.
www user &quot;www-data&quot;

# This is the user which gotwebd should run as.
#
# Note that this user must have permission to read the repositories
# set via `repos_path`.
#
# This should be an unprivileged user.
user n6tadam

# This is the unix domain socket gotwebd will create and listen on.
# This must also be set correctly in nginx's configuration.
listen on socket &quot;/tmp/gotwebd.sock&quot;

# Because we told nginx that we wanted to serve up gotwebd traffic via
# `/gotweb`, we should let gotwebd know this is also where traffic is coming
# from.
gotweb_url_root &quot;/gotweb&quot;

# Matches the home directory of the &quot;www user&quot;.
#
# Note that it is assumed that under this directory
chroot &quot;/var/www&quot;

server &quot;localhost&quot; {
	disable authentication
	site_name &quot;Public repos&quot;
	site_owner &quot;Thomas Adam&quot;
	site_link &quot;Thomas' Projects&quot;

	# This is where all the bare repos live.
	repos_path &quot;/home/n6tadam/p/got/root/repos&quot;
}</pre> <p>Note that with the configuration above, gotwebd(8) expects to serve up artefacts relative to the chroot path, which defaults to: “htdocs/gotwebd”. These files might be packaged already, and might live somewhere under “/usr/share/got-portable/”. However, they are packaged in the release tarball, and the “gotwebd/files/htdocs/gotwebd” directory should be copied to “htdocs/” relative to the chroot line in gotwebd's configuration file.</p> <h2>SEE ALSO</h2>
<p>got(1), gotwebd.conf(5), gotwebctl(8), <a href="/docs/linux/man/8-nginx/">nginx</a>(8)</p> <h2>AUTHORS</h2>
<p>Thomas Adam &lt;<a href="mailto:thomas@xteddy.org">thomas@xteddy.org</a>&gt;</p>
