---

title: "atomic-upload(1)"
name: "atomic-upload"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atomic-upload/"
description: "atomic-push – push Image to repository"
---

<p> atomic-push &#8211; push Image to repository </p>
<h2>SYNOPSIS</h2>
<p> <code>atomic push</code> [<code>-a</code>][<code>--activation_key</code>[=<i>ACTIVATION_KEY</i>]] [<code>--debug</code>] [<code>-h</code>|<code>--help</code>] [<code>--pulp</code>] [<code>-p</code>][<code>--password</code>[=<i>PASSWORD</i>]] [<code>-r</code>][<code>--repository_id</code>[=<i>REPOSITORY_ID</i>]] [<code>--satellite</code>] [<code>--sign-by</code>] [<code>--t</code>][<code>--type</code>] [<code>-u</code>][<code>--username</code>[=<i>USERNAME</i>]] [<code>-U</code>][<code>--url</code>[=<i>URL</i>]] [<code>--verify_ssl</code>[=<i>VERIFY_SSL</i>]] </p>
<h2>DESCRIPTION</h2>
<p> <code>atomic push</code> will push the image to the repository. Defaults to docker repository; can also upload to satellite or pulp repository. </p>
<h2>OPTIONS:</h2>
<p> <code>-a ACTIVATION_KEY</code> <code>--activation_key ACTIVATION_KEY</code><br/>
&nbsp;&nbsp;Activation Key </p>
<p> <code>--debug</code><br/>
&nbsp;&nbsp;Debug mode </p>
<p> <code>-h</code> <code>--help</code><br/>
&nbsp;&nbsp;Print usage statement </p>
<p> <code>-p PASSWORD</code> <code>--password PASSWORD</code><br/>
&nbsp;&nbsp;Password for remote registry </p>
<p> <code>--pulp</code><br/>
&nbsp;&nbsp;Push using the pulp protocol, defaults to using docker push </p>
<p> <code>--r REPO_ID</code> <code>--repository_id REPO_ID</code><br/>
&nbsp;&nbsp;Repository ID </p>
<p> <code>--satellite</code><br/>
&nbsp;&nbsp;Upload using the satellite protocol;&nbsp;defaults to using docker push </p>
<p> <code>--sign-by</code><br/>
&nbsp;&nbsp;Override the default signing identity defined in&nbsp;/etc/atomic.conf. Atomic push will always sign if there is a default<br/>
&nbsp;&nbsp;identity or you pass an indentity here.&nbsp;&nbsp;If there is a default identity, you can pass&nbsp;<code>None</code>&nbsp;to&nbsp;<code>--sign-by</code>&nbsp;and<br/>
signing will be disabled. </p>
<p> <code>-t REGISTRY_TYPE</code> <code>--type REGISTRY_TYPE</code><br/>
&nbsp;&nbsp;Change the registry type,&nbsp;<code>docker|atomic</code>.&nbsp;&nbsp;atomic registry type is an OpenShift-based registry with an API supporting image signatures. Default is&nbsp;<code>docker</code>. </p>
<p> <code>-u USERNAME</code> <code>--username USERNAME</code><br/>
&nbsp;&nbsp;Username for remote registry </p>
<p> <code>-U URL</code> <code>--url URL</code><br/>
&nbsp;&nbsp;URL for remote registry </p>
<p> <code>--verify_ssl</code><br/>
&nbsp;&nbsp;Flag to verify ssl of registry </p>
<h2>HISTORY</h2>
<p> April 2015, Originally compiled by Daniel Walsh (dwalsh at redhat dot com) </p>
<p> July 2015, Edited by Jenny Ramseyer (jramseye at redhat dot com) </p>
<p> September 2015, Edited by Daniel Walsh (dwalsh at redhat dot com) </p>
<p> September 2016, Updated by Brent Baude (bbaude at redhat dot com) </p>
