---
title: "VM::EC2::DB::Parameter::Group::Status(3)"
name: "vm-ec2-db-parameter-group-status"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-parameter-group-status/"
description: "VM::EC2::DB::Parameter::Group::Status – An RDS Database Parameter Group Status object"
---

<p>VM::EC2::DB::Parameter::Group::Status – An RDS Database Parameter Group Status object</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 $ec2 = VM::EC2-&gt;new(...);
 $db = $ec2-&gt;create_db_instance(...);
 @param_status = $db-&gt;DBParameterGroups;
 print $_-&gt;DBParameterGroupName,'=',$_-&gt;ParameterApplyStatus,"\n" foreach @status;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents a DB Parameter Group Status. It is returned as an element by the following calls: <b>create_db_instance()</b>, <b>create_db_instance_read_replica()</b>, <b>delete_db_instance()</b>, <b>modify_db_instance()</b>, <b>reboot_db_instance()</b>, and <b>restore_db_instance_from_db_snapshot()</b>.</p> <h2>METHODS</h2>
<pre> DBParameterGroupName        --  The Parameter Group Name
 ParameterApplyStatus        --  The Status of the Parameter Group
 parameter_group             --  Provides a VM::EC2::DB::Parameter::Group object
</pre> <h2>STRING OVERLOADING</h2>
<p>In string context, the object returns the Parameter Apply Status.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance VM::EC2::DB::Parameter::Group</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
