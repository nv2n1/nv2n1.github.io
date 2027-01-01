---
title: "globus-gatekeeper-admin(8)"
name: "globus-gatekeeper-admin"
section: "8"
letter: "g"
url: "/docs/linux/man/8-globus-gatekeeper-admin/"
description: "globus-gatekeeper-admin – Manage globus-gatekeeper services"
---

<p>globus-gatekeeper-admin – Manage globus-gatekeeper services</p> <h2>SYNOPSIS</h2>
<p>globus-gatekeeper-admin [-h]</p><p>globus-gatekeeper-admin -l [-n NAME]</p><p>globus-gatekeeper-admin -e SERVICE [-n NAME]</p><p>globus-gatekeeper-admin -E</p><p>globus-gatekeeper-admin -d SERVICE</p><h2>DESCRIPTION</h2>
<p>The <b>globus-gatekeeper-admin</b> program manages service entries which are used by the <b>globus-gatekeeper</b> to execute services. Service entries are located in the /etc/grid-services directory. The <b>globus-gatekeeper-admin</b> can list, enable, or disable specific services, or set a service as the default. The <i>-h</i> command-line option shows a brief usage message.</p>
<p>The <b>-l</b> command-line option to <b>globus-gatekeeper-admin</b> will cause it to list all of the services which are available to be run by the <b>globus-gatekeeper</b>. In the output, the service name will be followed by its status in brackets. Possible status strings are <b>ENABLED</b>, <b>DISABLED</b>, and <b>ALIAS to </b><b></b><i>NAME</i>, where <i>NAME</i> is another service name.</p>
<p>If the <b>-n </b><b></b><i>NAME</i> is used, then only information about the service named <i>NAME</i> is printed.</p>
<p>The <b>-e </b><b></b><i>SERVICE</i> command-line option to <b>globus-gatekeeper-admin</b> will cause it to enable a service so that it may be run by the <b>globus-gatekeeper</b>.</p>
<p>If the <b>-n </b><b></b><i>NAME</i> option is used as well, then the service will be enabled with the alias <i>NAME</i>.</p>
<p>The <b>-E</b> command-line option to <b>globus-gatekeeper-admin</b> will cause it to enable a service alias with the name jobmanager. The <b>globus-gatekeeper-admin</b> program will choose the first service it finds as the default. To enable a particular service as the default, use the <b>-e</b> parameter described above with the <b>-n</b> parameter.</p>
<p>The <b>-d </b><b></b><i>SERVICE</i> command-line option to <b>globus-gatekeeper-admin</b> will cause it to disable a service so that it may not be run by the <b>globus-gatekeeper</b>. All aliases to a disabled service are also disabled.</p> <h2>FILES</h2>
<p>The following files affect <b>globus-gatekeeper-admin</b> execution:</p>
<p><b>/etc/grid-services</b></p>
<p>Default location of enabled gatekeeper service descriptions.</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
