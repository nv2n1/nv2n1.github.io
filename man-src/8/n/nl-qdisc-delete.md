---
title: "nl-qdisc-delete(8)"
name: "nl-qdisc-delete"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nl-qdisc-delete/"
description: "nl-qdisc-{add|list|delete} – Manage queueing disciplines"
---

<p>nl-qdisc-{add|list|delete} – Manage queueing disciplines</p> <h2>SYNOPSIS</h2>
<p>nl-qdisc-add --dev dev --parent id [OPTIONS] qdisc-type [QDISC]</p><p>nl-qdisc-delete [ --interactive ] [OPTIONS]</p><p>nl-qdisc-list [OPTIONS]</p><h2>DESCRIPTION</h2>
<p>The nl-qdisc tools allow to manage and configure queueing disciplines (qdiscs) in the kernel.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Print help text to console and exit.</dd> 
<dt><b>-v</b> or <b>--version</b></dt> 
<dd>Print versioning information to console and exit.</dd> 
<dt><b>-q</b> or <b>--quiet</b></dt> 
<dd>Do not print informal notifications about actions taken to the console. By default a short description of each qdisc added/update/deleted will be printed to the console. This option disables this behaviour.</dd> 
<dt><b>-d</b> or <b>--dev</b>=DEV</dt> 
<dd>Network device the qdisc is attached to.</dd> 
<dt><b>-p</b> or <b>--parent</b>=ID</dt> 
<dd>Identifier of the parent qdisc/class this qdisc is attached to. The identifier can be specified as classid, name or one of the special values &quot;root&quot; or &quot;ingress&quot;.</dd> 
<dt><b>-i</b> or <b>--id</b>=ID</dt> 
<dd>Identifier of qdisc. It can be specified as classid or name.  </dd>
</dl> <h3>nl-qdisc-add Options</h3>
<dl> 
<dt><b>--update</b></dt> 
<dd>Update qdisc if it already exists, otherwise attempting to add a qdisc which already exists will result in an error. This does not include changing the type of the qdisc, use --replace if you wish to do so.</dd> 
<dt><b>--replace</b></dt> 
<dd>Replace or update qdisc if it already exists. Same behaviour as --update but will completely replace the qdisc if it exists already.</dd> 
<dt><b>--update-only</b></dt> 
<dd>Update an existing qdisc but do not create it if it does not exist.</dd> 
<dt><b>--replace-only</b></dt> 
<dd>Update or replace an existing qdisc but do not create it if it does exist.  </dd>
</dl> <h3>nl-qdisc-delete Options</h3>
<dl> 
<dt><b>--interactive</b></dt> 
<dd>The interactive mode requires confirmation by the user for each qdisc deleted. It will print a prompt for each qdisc matching the provided filter and requires the user to answer 'y'es or 'n'o.</dd> 
<dt><b>--yes</b></dt> 
<dd>Make the default answer for interactive prompts be 'y'es. This option is also required to delete all qdiscs on all network devices.</dd> 
<dt><b>-k</b> or <b>--kind</b>=TYPE</dt> 
<dd>Only delete qdiscs of this type.  </dd>
</dl> <h3>nl-qdisc-list Options</h3>
<dl> 
<dt><b>--details</b></dt> 
<dd>Show detailed information for each qdisc listed.</dd> 
<dt><b>--stats</b></dt> 
<dd>Show statistics information for each qdisc listed. This option will also turn on detailed information automatically.</dd> 
<dt><b>-r</b> or <b>--recursive</b></dt> 
<dd>List all TC objects recurisvely attached to all qdiscs matching the filter.</dd> 
<dt><b>-k</b> or <b>--kind</b>=TYPE</dt> 
<dd>Only list qdiscs of this type.  </dd>
</dl> <h2>USAGE</h2>
<p>Add a HTB root qdisc with id &quot;5:&quot;:</p>

<p>nl-qdisc-add --dev eth0 --parent root --id 5: htb</p>
<p>List all qdiscs on eth0 and print statistical data:</p>

<p>nl-qdisc-list --stats --dev eth0</p>
<p>Delete the qdisc &quot;5:&quot;:</p>
<p>nl-qdisc-delete --id 5:</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nl-classid-lookup/">nl-classid-lookup</a>(8)</b></p>
 <h2>AUTHOR</h2>
<p>Thomas Graf is the original author and current maintainer of libnl and libnl tools. Many people have contributed to it since.</p>
