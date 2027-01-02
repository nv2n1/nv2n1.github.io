---
title: "lg_intro(7)"
name: "lg_intro"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lg_intro/"
description: "lg_intro – introduction to the looking glass"
---

<p>lg_intro – introduction to the looking glass</p> <h2>INTRODUCTION</h2>
<p>The <b>looking glass</b> offers a web based interface to routers to users without their needing permission to login to the router. This may be a perfect interface for customer support or less savvy folks, and many ISPs have given public access to such an interface as a &quot;route server.&quot;</p> <h2>DESCRIPTION</h2>
<p>The looking glass consists of two CGI <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) scripts, <i>lg.cgi</i> and <i>lgform.cgi</i>, and the <b><a href="/docs/linux/man/5-lg-conf/">lg.conf</a></b>(5) configuration file.</p>
<p>Both of these scripts begin with reading the configuration file. If there is an error in the file's syntax or if the file can not be found, error messages will be displayed on standard-error. The Apache http server redirects standard-error to its error log file by default.</p>
<p>lgform.cgi displays a html form consisting of a list of possible router commands that can be run and a scrolling list of routers that these commands may be run on. When the form is submitted, lg.cgi is run.</p>
<p>lg.cgi begins by performing some basic checks on the arguments passed to it. If these checks pass, lg.cgi either displays cached data from a previous invocation, if that data exists and is within the cache interval, or uses <b><a href="/docs/linux/man/1-clogin/">clogin</a></b>(1) to login to the device and execute the command. The results of the command are cached if applicable and displayed for the user.</p> <h2>GETTING STARTED</h2>
<p>Besides <b><a href="/docs/linux/man/5-lg-conf/">lg.conf</a></b>(5), additional instructions for setting up the looking glass can be found in the README file under <i>/var/lib/rancid/README.lg</i>.</p>
<p>Note that the looking glass scripts require a few perl modules not included with rancid. Rancid's configure process does not check for these. See the README file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-cloginrc/">cloginrc</a></b>(5), <b><a href="/docs/linux/man/1-clogin/">clogin</a></b>(1), <b><a href="/docs/linux/man/5-lg-conf/">lg.conf</a></b>(5)</p> <h2>HISTORY</h2>
<p>Rancid's looking glass is based on Ed Kern's (included by permission, thanks Ed!), which could once be found on http://nitrous.digex.net/ but has apparently been removed. Support for Juniper and Foundry devices, use of rancid's device login scripts, and additional commands and checks have been added to the original.</p>
