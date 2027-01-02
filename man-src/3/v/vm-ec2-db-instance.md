---
title: "VM::EC2::DB::Instance(3)"
name: "vm-ec2-db-instance"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-instance/"
description: "VM::EC2::DB::Instance – Object describing an Amazon RDS instance"
---

<p>VM::EC2::DB::Instance – Object describing an Amazon RDS instance</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2      = VM::EC2-&gt;new(...);
  $db = $ec2-&gt;describe_db_instances('mydbinstance');
  
  $auto_upgrade = $db-&gt;AutoMinorVersionUpgrade;
  $az = $db-&gt;AvailabilityZone;
  $bkup_days = $db-&gt;BackupRetentionPeriod;
  $charset = $db-&gt;CharacterSetName;
  $class = $db-&gt;DBInstanceClass;
  $status = $db-&gt;DBInstanceStatus;
  $db_name = $db-&gt;DBName;
  @parm_grps = $db-&gt;DBParameterGroups;
  @sec_grps = $db-&gt;DBSecurityGroups;
  @subnet_grps = $db-&gt;DBSecurityGroups;
  $endpt = $db-&gt;Endpoint;
  $engine = $db-&gt;Engine;
  $version = $db-&gt;EngineVersion;
  $create_time = $db-&gt;InstanceCreateTime;
  $iops = $db-&gt;Iops;
  $latest_restorable_time = $db-&gt;LatestRestorableTime;
  $license = $db-&gt;LicenseModel;
  $user = $db-&gt;MasterUsername;
  $multi_az = $db-&gt;MultiAZ;
  @option_grp_memberships = $db-&gt;OptionGroupMemberships;
  @pending_vals = $db-&gt;PendingModifiedValues;
  $backup_window = $db-&gt;PreferredBackupWindow; 
  $maint_window = $db-&gt;PreferredMaintenanceWindow;
  $publicly_accessible = $db-&gt;PubliclyAccessible;
  @ids = $db-&gt;ReadReplicaDBInstanceIdentifiers;
  $id = $db-&gt;ReadReplicaSourceDBInstanceIdentifier;
  $sec_zone = $db-&gt;SecondaryAvailabilityZone;
  @vpc_grps = $db-&gt;VpcSecurityGroups;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon RDS DB instance, and is returned by VM::EC2-&gt;<b>describe_db_instances()</b>. In addition to methods to query the instance's attributes, there are methods that allow you to manage the instance's lifecycle, including start, stopping, and terminating it.</p>  <h2>LIFECYCLE METHODS</h2>
<p>There is no concept of 'stopping' an RDS instance other than deletion. In this sense an RDS instance is much different than an EC2 instance. Rebooting is possible and the only means to apply some changes to the database.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the DBInstanceIdentifier.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
