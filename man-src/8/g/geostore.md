---
title: "geostore(8)"
name: "geostore"
section: "8"
letter: "g"
url: "/docs/linux/man/8-geostore/"
description: "geostore – geo cluster attribute manager"
---

<p>geostore – geo cluster attribute manager</p> <h2>SYNOPSIS</h2>
<p>geostore set [-t ticket] [-s site] [-c config] attribute value</p><p>geostore get [-t ticket] [-s site] [-c config] attribute</p><p>geostore delete [-t ticket] [-s site] [-c config] attribute</p><p>geostore list [-t ticket] [-s site] [-c config]</p><h2>DESCRIPTION</h2>
<p>Applications running in GEO cluster environments may need more information apart from tickets to make decisions. One example may be the status of data replication.</p>
<p><i>geostore</i> is a helper program to manage site attributes. The attributes are defined on a per-ticket basis, that is every ticket may have one or more attributes.</p>
<p>It can set an attribute value, retrieve an attribute, or delete it. The attributes are stored in the CIB status section which is managed by the pacemaker <i>cib</i> process. <i><a href="/docs/linux/man/8-boothd/">boothd</a>(8)</i> provides transport for attributes to other sites.</p>
<p><i><a href="/docs/linux/man/8-crm_ticket/">crm_ticket</a>(8)</i> is invoked at the target site to manage the attributes.</p> <h2>SHORT EXAMPLES</h2> <pre># geostore set -t ticket-A -s other bigdb-repl-status UPTODATE
# geostore get -t ticket-A -s other bigdb-repl-status
# geostore delete -t ticket-A -s 44.0.0.61 bigdb-repl-status
# geostore list -t ticket-A -s other</pre> <h2>OPTIONS</h2>
<p><b>-t</b></p>
<p>Ticket scope of the attribute (required, if more than one ticket is configured).</p>
<p><b>-s</b></p>
<p>Site address or name where the attribute is to be stored/retrieved.</p> <pre>The special value 'other' can be used to specify the other
site. Obviously, in that case, the booth configuration must
have exactly two sites defined.</pre> <p><b>-c</b> <i>configfile</i></p>
<p>Configuration to use.</p><p>Can be a full path to a configuration file, or a short name; in the latter case, the directory <i>/etc/booth</i> and suffix <i>.conf</i> are added. Per default <i>booth</i> is used, which results in the path <i>/etc/booth/booth.conf</i>.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Give a short usage output.</p> <h2>COMMANDS</h2>
<p><i>set</i></p>
<p>Sets the attribute to the value.</p>
<p><i>get</i></p>
<p>Get the attribute value and print it to <i>stdout</i>. If the attribute doesn’t exist, appropriate error message is printed to <i>stderr</i>.</p>
<p><i>delete</i></p>
<p>Delete the attribute. If the attribute doesn’t exist, appropriate error message is printed to <i>stderr</i>.</p>
<p><i>list</i></p>
<p>List all attributes and their values stored at the site.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success.</p>
<p><b>1</b></p>
<p>Request failed or bad usage.</p> <h2>RESOURCES</h2>
<p>GitHub: <i></i> &lt;https://github.com/ClusterLabs/booth&gt;</p> <h2>COPYING</h2>
<p>Copyright © 2015 Dejan Muhamedagic <i></i> &lt;dmuhamedagic@suse.com&gt;</p>
<p>Free use of this software is granted under the terms of the GNU General Public License (GPL) as of version 2 (see COPYING file) or later.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-boothd/">boothd</a>(8)</i>, <i><a href="/docs/linux/man/8-crm_attribute/">crm_attribute</a>(8)</i></p>
