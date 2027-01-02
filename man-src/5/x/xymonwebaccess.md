---
title: "xymonwebaccess(5)"
name: "xymonwebaccess"
section: "5"
letter: "x"
url: "/docs/linux/man/5-xymonwebaccess/"
description: "xymon-webaccess – Web-based access controls in Xymon"
---

<p>xymon-webaccess – Web-based access controls in Xymon</p>
 <h2>DESCRIPTION</h2>
<p>Xymon does not provide any built-in authentication (login) mechanism. Instead, it relies on the access controls available in your web server, e.g. the Apache <b>mod_auth</b> modules.</p>
<p>This provides a simple way of controlling access to the physical directories that make up the pages and subpages with the hosts defined in your Xymon <i>hosts.cfg(5)</i> setup - you can use the Apache &quot;require&quot; setting to allow or deny access to information on any page, usually through the use of a &quot;Require group ...&quot; setting. The group name then refers to one or more groups in an Apache <b>AuthGroupFile</b> file.</p>
<p>However, this does not work for the Xymon CGI programs since they are used to fetch information about all hosts in Xymon, but there is only a single directory holding all of the CGI's. So here you can only require that the user is logged-in (the Apache &quot;Require valid-user&quot; directive). A user with a login can - if he knows the hostname - manipulate the request sent to the webserver and fetch information about any status by use of the Xymon CGI programs, even though he cannot see the overview webpages.</p>
<p>To alleviate this situation, the following Xymon CGI's support a &quot;--access=FILENAME&quot; option, where FILENAME is an Apache compatible group-definitions file: <br/> <i>svcstatus.cgi(1)</i> <br/> <i>acknowledge.cgi(1)</i> <br/> <i>enadis.cgi(1)</i> <br/> <i>appfeed.cgi(1)</i></p>
<p>When invoked with this option the CGI will read the Apache group-definitions file, and assume that an Apache <b>group</b> maps to a Xymon <b>page</b>, and then - based on the logged-in userid - determine which pages and hosts the user is allowed access to. Only information about those hosts will be made available by the CGI tool.</p>
<p>Members of the group <b>root</b> has access to all hosts.</p>
<p>Access will also be granted, if the user is a member of a group with the same name as the <b>host</b> being requested, or as the <b>statuscolumn</b> being requested.</p>
 <h2>SEE ALSO</h2>
<p>The Apache &quot;Authentication, Authorization and Access Control&quot; documentation, http://httpd.apache.org/docs/2.2/howto/auth.html</p>
