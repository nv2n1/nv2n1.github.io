---
title: "VM::EC2::REST::relational_database_service(3)"
name: "vm-ec2-rest-relational_database_service"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-relational_database_service/"
description: "VM::EC2::REST::relational_database_service"
---

<h2>NAME VM::EC2::REST::relational_database_service - accessors for the AWS Relational Database Service</h2> <h2>SYNOPSIS</h2>
<pre><code>use VM::EC2 ':rds';</code></pre><h2>METHODS</h2>
<p>These methods give access and control over the AWS Relational Database Service. RDS provides easy access to creating and managing an Oracle or MySQL database in the AWS cloud.</p>
<p>Implemented: AddSourceIdentifierToSubscription AddTagsToResource AuthorizeDBSecurityGroupIngress CopyDBSnapshot CreateDBInstance CreateDBInstanceReadReplica CreateDBParameterGroup CreateDBSecurityGroup CreateDBSnapshot CreateDBSubnetGroup CreateEventSubscription CreateOptionGroup DescribeDBEngineVersions DescribeDBInstances DescribeDBParameterGroups DescribeDBParameters DescribeDBSecurityGroups DescribeDBSnapshots DescribeDBSubnetGroups DescribeEngineDefaultParameters DescribeEventCategories DescribeEventSubscriptions DescribeEvents DescribeOptionGroupOptions DescribeOptionGroups DescribeOrderableDBInstanceOptions DescribeReservedDBInstances DescribeReservedDBInstancesOfferings DownloadDBLogFilePortion ListTagsForResource ModifyDBInstance ModifyDBParameterGroup ModifyDBSubnetGroup ModifyEventSubscription ModifyOptionGroup PromoteReadReplica PurchaseReservedDBInstancesOffering RebootDBInstance RemoveSourceIdentifierFromSubscription RemoveTagsFromResource ResetDBParameterGroup RestoreDBInstanceFromDBSnapshot RestoreDBInstanceToPointInTime RevokeDBSecurityGroupIngress</p>
<p>Unimplemented: <br/> (none)</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h3>$ec2-&gt;add_source_identifier_to_subscription(%args)</h3>
<p>Adds a source identifier to an existing RDS event notification subscription.</p>
<p>Required arguments:</p>

<pre> -source_identifier                    The identifier of the event source to be added.
 -subscription_name                    The name of the RDS event notification subscription you want
                                       to add a source identifier to.
</pre>
<p>Returns a VM::EC2::DB::Event::Subscription object.</p> <h3>$ec2-&gt;add_tags_to_resource(-resource_name =&gt; $name, -tags =&gt; \@tags)</h3>
<p>Adds metadata tags to an Amazon RDS resource. These tags can also be used with cost allocation reporting to track costs associated with Amazon RDS resources, or used in a Condition statement in an IAM policy for Amazon RDS.</p>
<p>Required arguments:</p>

<pre> -resource_name     The Amazon RDS resource the tags will be removed from.  This value is an Amazon
                    Resource Name (ARN).  For information about creating an ARN, see Constructing
                    an RDS Amazon Resource Name (ARN) at:
                    http://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.html#USER_Tagging.ARN
 -tags              hashref or arrayref of hashrefs containing tag Key/Value pairs
</pre>
<p>This method does not return a value but will raise an error if unsuccessful.</p> <h3>$sg = $ec2-&gt;authorize_db_security_group_ingress(%args)</h3>
<p>Enables ingress to a DBSecurityGroup using one of two forms of authorization. First, EC2 or VPC security groups can be added to the DBSecurityGroup if the application using the database is running on EC2 or VPC instances. Second, IP ranges are available if the application accessing your database is running on the Internet.</p>
<p>Required arguments:</p>

<pre> -db_security_group_name               The name of the DB Security Group to add authorization to.
</pre>
<p>Optional arguments:</p>

<pre> -cidrip                               The IP range to authorize.
 -ec2_security_group_id                ID of the EC2 Security Group to authorize.  For VPC DB 
                                       security groups, EC2SecurityGroupId must be provided.
 -ec2_security_group_name              Name of the EC2 Security Group to authorize.
 -ec2_security_group_owner_id          AWS Account Number of the owner of the EC2 Security Group
                                       specified in the -ec2_security_group_name parameter.
</pre>
<p>Returns a VM::EC2::DB::SecurityGroup object.</p> <h3>$snapshot = $ec2-&gt;copy_db_snapshot(-source_db_snapshot_identifier =&gt; $db_id, -target_db_snapshot_identifier =&gt; $snap_id)</h3>
<p>Copies the specified DBSnapshot. The source DBSnapshot must be in the &quot;available&quot; state.</p>
<p>Required arguments:</p>

<pre> -source_db_snapshot_identifier        The identifier for the source DB snapshot.
                                       Constraints:
                                       * Must specify a valid system snapshot in
                                         the &quot;available&quot; state
                                       * If the source snapshot is in the same
                                         region as the copy, specify a valid DB
                                         snapshot identifier
                                       * If the source snapshot is in a different
                                         region than the copy, specify a valid DB
                                         snapshot ARN
                                         For more information, see:
                                         http://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_CopySnapshot.html
 -target_db_snapshot_identifier        The identifier for the copied snapshot.
                                       Constraints:
                                       * Cannot be null, empty, or blank
                                       * Must contain from 1 to 255 alphanumeric
                                         characters or hyphens
                                       * First character must be a letter
                                       * Cannot end with a hyphen or contain two
                                         consecutive hyphens
 -source                               Alias for -source_db_snapshot_identifier
 -target                               Alias for -target_db_snapshot_identifier
</pre>
<p>Optional arguments:</p>

<pre> -tags                                 hashref or arrayref of hashrefs containing Key/Value pairs
</pre>
<p>Returns a VM::EC2::DB::Snapshot object.</p> <h3>$instance = $ec2-&gt;create_db_instance(%args)</h3>
<p>Creates a new DB instance.</p>
<p>Required arguments:</p>

<pre> -allocated_storage                    MySQL:
                                        * Must be an integer from 5 to 1024.
                                       Oracle:
                                        * Must be an integer from 10 to 1024.
                                       SQL Server:
                                        * Must be an integer from 200 to 1024
                                          (Standard Edition and Enterprise Edition)
                                          or from 30 to 1024 (Express Edition and
                                          Web Edition)
 -db_instance_class                    The compute and memory capacity of the DB Instance.
                                       db.t1.micro | db.m1.small | db.m1.medium | db.m1.large |
                                       db.m1.xlarge | db.m2.xlarge |db.m2.2xlarge | db.m2.4xlarge
 -db_instance_identifier               The DB Instance identifier. This parameter is stored as a
                                       lowercase string.
                                       Constraints:
                                        * Must contain from 1 to 63 alphanumeric characters or
                                          hyphens (1 to 15 for SQL Server).
                                        * First character must be a letter.
                                        * Cannot end with a hyphen or contain two consecutive
                                          hyphens.
 -engine                               The name of the database engine to be used for this
                                       instance.
                                       Valid values:  MySQL | oracle-se1 | oracle-se | oracle-ee |
                                        sqlserver-ee | sqlserver-se | sqlserver-ex | sqlserver-web
 -master_user_password                 The password for the master database user. Can be any
                                       printable ASCII character except &quot;/&quot;, &quot;\&quot;, or &quot;@&quot;.
                                       Constraints:
                                        * MySQL:  Must contain from 8 to 41 alphanumeric characters.
                                        * Oracle: Must contain from 8 to 30 alphanumeric characters.
                                        * SQL Server: Must contain from 8 to 128 alphanumeric
                                          characters.
 -master_username                      The name of master user for the client DB Instance.
                                       Constraints:
                                         * First character must be a letter.
                                         * Cannot be a reserved word for the chosen database engine.
                                        MySQL:
                                         * Must be 1 to 16 alphanumeric characters.
                                        Oracle:
                                         * Must be 1 to 30 alphanumeric characters.
                                        SQL Server:
                                         * Must be 1 to 128 alphanumeric characters.
</pre>
<p>Optional arguments:</p>

<pre> -auto_minor_version_upgrade           Indicates that minor engine upgrades will be applied
                                       automatically to the DB Instance during the maintenance
                                       window.  (Boolean).  Default: true
 -availability_zone                    The EC2 Availability Zone that the database instance will
                                       be created in.
                                       Default: A random, system-chosen Availability Zone in the
                                                endpoint's region.
 -backup_retention_period              The number of days for which automated backups are retained.
                                       Setting this parameter to a positive number enables backups.
                                       Setting this parameter to 0 disables automated backups.
                                       Default: 1
                                       Constraints:
                                        * Must be a value from 0 to 8
                                        * Cannot be set to 0 if the DB Instance is a master instance
                                          with read replicas
 -character_set_name                   For supported engines, indicates that the DB Instance should
                                       be associated with the specified CharacterSet.
 -db_name                              The meaning of this parameter differs according to the
                                       database engine you use.
                                       MySQL:
                                         The name of the database to create when the DB Instance
                                         is created. If this parameter is not specified, no database
                                         is created in the DB Instance.
                                         Constraints:
                                         * Must contain 1 to 64 alphanumeric characters
                                         * Cannot be a reserved word
                                       Oracle:
                                         The Oracle System ID (SID) of the created DB Instance.
                                         Constraints:
                                         * Cannot be longer than 8 characters
                                       SQL Server:
                                         Not applicable. Must be null.
 -db_parameter_group_name              The name of the DB Parameter Group to associate with this
                                       DB instance. If this argument is omitted, the default
                                       DBParameterGroup for the specified engine will be used.
                                       Constraints:
                                       * Must be 1 to 255 alphanumeric characters
                                       * First character must be a letter.
                                       * Cannot end with a hyphen or contain two consecutive
                                         hyphens
 -db_security_groups                   An arrayref of DB Security Groups to associate with the
                                       instance
 -db_subnet_group_name                 A DB Subnet Group to associate with this DB Instance.
                                       If not specified, then it is a non-VPC DB instance.
 -engine_version                       The version number of the database engine to use.
 -iops                                 The amount of Provisioned IOPS initially allocated.
                                       Integer between 100-1000
 -license_model                        License model information for this DB Instance.
                                       Valid values: license-included |
                                                     bring-your-own-license |
                                                     general-public-license
 -multi_az                             Specifies if the DB Instance is a Multi-AZ deployment.
                                       You cannot set the -availability_zone argument if the
                                       -multi_az argument is set to true.
 -option_group_name                    Indicates that the DB Instance should be associated
                                       with the specified option group.
 -port                                 The port number on which the database accepts
                                       connections.
                                       MySQL:
                                        * Default: 3306, Valid values: 1150-65535
                                       Oracle:
                                        * Default: 1521, Valid values: 1150-65535
                                       Oracle:
                                        * Default: 1433, Valid values: 1150-65535 except
                                          1434 and 3389.
 -preferred_backup_window              The daily time range during which automated backups are
                                       created if automated backups are enabled using the
                                       -backup_retention_period argument.
                                       Default: Default: A 30-minute window selected at random
                                       from an 8-hour block of time per region. The following
                                       list shows the time blocks for each region from which
                                       the default backup windows are assigned.
                                       * US-East (Northern Virginia) Region: 03:00-11:00 UTC
                                       * US-West (N. California, Oregon) Region: 06:00-14:00 UTC
                                       * EU (Ireland) Region: 22:00-06:00 UTC
                                       * Asia Pacific (Singapore) Region: 14:00-22:00 UTC
                                       * Asia Pacific (Tokyo) Region: 17:00-03:00 UTC
                                       Constraints:
                                        * Must be in the format hh24:mi-hh24:mi
                                        * Times in Universal Time Coordinated (UTC).
                                        * Must not conflict with the preferred maintenance window.
                                        * Must be at least 30 minutes.
 -preferred_maintenance_window         The weekly time range (in UTC) during which system
                                       maintenance can occur.
                                       Format: ddd:hh24:mi-ddd:hh24:mi
                                       Default: A 30-minute window selected at random from an 8-hour
                                       block of time per region, occurring on a random day of the
                                       week. The following list shows the time blocks for each
                                       region from which the default maintenance windows are
                                       assigned.
                                       * US-East (Northern Virginia) Region: 03:00-11:00 UTC
                                       * US-West (N. California, Oregon) Region: 06:00-14:00 UTC
                                       * EU (Ireland) Region: 22:00-06:00 UTC
                                       * Asia Pacific (Singapore) Region: 14:00-22:00 UTC
                                       * Asia Pacific (Tokyo) Region: 17:00-03:00 UTC
                                       Valid Days: Mon, Tue, Wed, Thu, Fri, Sat, Sun
                                       Constraints: Minimum 30-minute window.
 -publicly_accessible                  Specifies the accessibility options for the DB instance. A
                                       value of true specifies an Internet-facing instance with a
                                       publicly resolvable DNS name, which resolves to a public IP
                                       address. A value of false specifies an internal instance with
                                       a DNS name that resolves to a private IP address.
                                       Default: The default behavior varies depending on whether a
                                       VPC has been requested or not. The following list shows the 
                                       default behavior in each case.
                                       * DefaultVPC:true
                                       * VPC:false
                                       If no DB subnet group has been specified as part of the
                                       request and the -publicly_accessible value has not been set,
                                       the DB instance will be publicly accessible. If a specific DB
                                       subnet group has been specified as part of the request and
                                       the PubliclyAccessible value has not been set, the DB
                                       instance will be private.
 -tags                                 hashref or arrayref of hashrefs containing Key/Value pairs
 -vpc_security_group_ids               A list of EC2 VPC Security Groups to associate with this
                                       DB Instance.
</pre>
<p>This method returns a VM::EC2::DB:Instance object.</p> <h3>$instance = $ec2-&gt;create_db_instance_read_replica(%args)</h3>
<p>Creates a DB Instance that acts as a Read Replica of a source DB Instance. All Read Replica DB Instances are created as Single-AZ deployments with backups disabled. All other DB Instance attributes (including DB Security Groups and DB Parameter Groups) are inherited from the source DB Instance, except as specified below. IMPORTANT: The source DB Instance must have backup retention enabled.</p>
<p>Required arguments:</p>

<pre> -db_instance_identifier               The DB Instance identifier of the Read Replica. This is the
                                       unique key that identifies a DB Instance. This parameter is
                                       stored as a lowercase string.
 -source_db_instance_identifier        The identifier of the DB Instance that will act as the source
                                       for the Read Replica.  Each DB Instance can have up to five
                                       Read Replicas.  Constraints: Must be the identifier of an
                                       existing DB Instance that is not already a Read Replica DB
                                       Instance.
</pre>
<p>Optional arguments:</p>

<pre> -auto_minor_version_upgrade           Indicates that minor engine upgrades will be applied
                                       automatically to the Read Replica during the maintenance
                                       window.  (Boolean)
 -availability_zone                    The Amazon EC2 Availability Zone that the Read Replica will
                                       be created in.  Default: A random, system-chosen
                                       Availability Zone in the endpoint's region.
 -db_instance_class                    The compute and memory capacity of the Read
                                       Replica.
                                       Valid Values: db.m1.small | db.m1.medium |
                                       db.m1.large | db.m1.xlarge | db.m2.xlarge |
                                       db.m2.2xlarge | db.m2.4xlarge
 -iops                                 The amount of Provisioned IOPS to be initially allocated for
                                       the DB Instance.
 -option_group_name                    The option group the DB instance will be associated with. If
                                       omitted, the default Option Group for the engine specified
                                       will be used.
 -port                                 The port number that the DB Instance uses for connections.
                                       Default: Inherits from the source instance
                                       Valid Values: 1150-65535
 -publicly_accessible                  Specifies the accessibility options for the DB instance. A
                                       value of true specifies an Internet-facing instance with a
                                       publicly resolvable DNS name, which resolves to a public IP
                                       address. A value of false specifies an internal instance with
                                       a DNS name that resolves to a private IP address.
                                       Default: The default behavior varies depending on whether a
                                       VPC has been requested or not. The following list shows the 
                                       default behavior in each case.
                                       * DefaultVPC:true
                                       * VPC:false
                                       If no DB subnet group has been specified as part of the
                                       request and the -publicly_accessible value has not been set,
                                       the DB instance will be publicly accessible. If a specific DB
                                       subnet group has been specified as part of the request and
                                       the PubliclyAccessible value has not been set, the DB
                                       instance will be private.
</pre>
<p>Returns a VM::EC2::DB::Instance object on success.</p> <h3>$group = $ec2-&gt;create_db_parameter_group(%args)</h3>
<p>Creates a new DB Parameter Group.</p>
<p>A DB Parameter Group is initially created with the default parameters for the database engine used by the DB Instance. To provide custom values for any of the parameters, you must modify the group after creating it using <b>modify_db_parameter_group()</b>. Once you've created a DB Parameter Group, you need to associate it with your DB Instance using <b>modify_db_instance()</b>. When you associate a new DB Parameter Group with a running DB Instance, you need to reboot the DB Instance for the new DB Parameter Group and associated settings to take effect.</p>
<p>Required arguments:</p>

<pre> -db_parameter_group_family            The DB Parameter Group Family name. A DB Parameter Group can
                                       be associated with one and only one DB Parameter Group
                                       Family, and can be applied only to a DB Instance running a
                                       database engine and engine version compatible with that DB
                                       Parameter Group Family.
 -db_parameter_group_name              The name of the DB Parameter Group.
                                       Constraints:
                                       * Must be 1 to 255 alphanumeric characters
                                       * First character must be a letter
                                       * Cannot end with a hyphen or contain two consecutive hyphens
                                       NOTE: This value is stored as a lower-case string.
 -description                          The description for the DB Parameter Group.
</pre>
<p>Returns a VM::EC2::DB::Parameter::Group object.</p> <h3>$group = $ec2-&gt;create_db_security_group(%args)</h3>
<p>Creates a new DB Security Group. DB Security Groups control access to a DB Instance if not in a VPC.</p>
<p>Required arguments:</p>

<pre> -db_security_group_description        The description for the DB Security Group.
 -db_security_group_name               The name for the DB Security Group. This value is stored as a
                                       lowercase string.
                                       Constraints: Must contain no more than 255
                                       alphanumeric characters or hyphens.
                                       Must not be &quot;Default&quot;.
 -name                                 Alias for -db_security_group_name
 -description                          Alias for -db_security_group_description
</pre>
<p>Returns a VM::EC2::DB::SecurityGroup object.</p> <h3>$dbsnap = $ec2-&gt;create_db_snapshot(-db_instance_identifier =&gt; $db_id, -db_snapshot_identifier =&gt; $snap_id)</h3>
<p>Creates a DB snapshot. The source DB instance must be in &quot;available&quot; state.</p>
<p>Required arguments:</p>

<pre> -db_instance_identifier               The DB instance identifier. This is the unique key that
                                       identifies a DB instance. This parameter is not case
                                       sensitive.
                                       Constraints:
                                       * Must contain from 1 to 63 alphanumeric
                                         characters or hyphens
                                       * First character must be a letter
                                       * Cannot end with a hyphen or contain two
                                         consecutive hyphens
 -db_snapshot_identifier               The identifier for the DB snapshot.
                                       Constraints:
                                       * Cannot be null, empty, or blank
                                       * Must contain from 1 to 255 alphanumeric
                                         characters or hyphens
                                       * First character must be a letter
                                       * Cannot end with a hyphen or contain two
                                         consecutive hyphens
 -db_id                                Alias for -db_instance_identifier
 -snapshot_id                          Alias for -db_snapshot_identifier
</pre>
<p>Returns a VM::EC2::DB::Snapshot object on success.</p> <h3>$subnet_group = $ec2-&gt;create_db_subnet_group(%args)</h3>
<p>Creates a new DB subnet group. DB subnet groups must contain at least one subnet in at least two availability zones in the region.</p>
<p>Required arguments:</p>

<pre> -db_subnet_group_description          The description for the DB subnet group.
 -db_subnet_group_name                 The name for the DB Subnet Group. This value is stored as a
                                       lowercase string.
                                       Constraints:
                                       * Must contain no more than 255 alphanumeric
                                         characters or hyphens.
                                       * Must not be &quot;Default&quot;.
 -subnet_ids                           Arrayref of subnet IDs for the subnet group.
 -description                          Alias for -db_subnet_group_description
 -name                                 Alias -db_subnet_group_name
</pre>
<p>Returns a VM::EC2::DB::Subnet::Group object on success.</p> <h3>$event_sub = $ec2-&gt;create_event_subscription(%args)</h3>
<p>Creates an RDS event notification subscription. This action requires a topic ARN (Amazon Resource Name) created by either the RDS console, the SNS console, or the SNS API. To obtain an ARN with SNS, you must create a topic in Amazon SNS and subscribe to the topic. The ARN is displayed in the SNS console.</p>
<p>You can specify the type of source (SourceType) you want to be notified of, provide a list of RDS sources (SourceIds) that triggers the events, and provide a list of event categories (EventCategories) for events you want to be notified of. For example, you can specify SourceType = db-instance, SourceIds = mydbinstance1, mydbinstance2 and EventCategories = Availability, Backup.</p>
<p>If you specify both the SourceType and SourceIds, such as SourceType = db-instance and SourceIdentifier = myDBInstance1, you will be notified of all the db-instance events for the specified source. If you specify a SourceType but do not specify a SourceIdentifier, you will receive notice of the events for that source type for all your RDS sources. If you do not specify either the SourceType nor the SourceIdentifier, you will be notified of events generated from all RDS sources belonging to your customer account.</p>
<p>Required arguments:</p>

<pre> -sns_topic_arn        The Amazon Resource Name (ARN) of the SNS topic created
                       for event notification. The ARN is created by Amazon SNS
                       when you create a topic and subscribe to it.
 -subscription_name    The name of the subscription.
</pre>
<p>Optional arguments:</p>

<pre> -enabled              Boolean; set to true to activate the subscription, set to
                       false to create the subscription but not active it.
 -event_categories     An arrayref of event categories for a -source_type that
                       you want to subscribe to.  You can see a list of the
                       categories for a given -source_type in the Events topic
                       in the Amazon RDS User Guide or by using the
                       describe_event_categories() call.  
 -source_ids           An arrayref of identifiers of the event sources for which
                       events will be returned.  If not specified, then all
                       sources are included in the response. An identifier must
                       begin with a letter and must contain only ASCII letters,
                       digits, and hyphens; it cannot end with a hyphen or
                       contain two consecutive hyphens.
 -source_type          The type of source that will be generating the events.
                       For example, if you want to be notified of events
                       generated by a DB instance, you would set this parameter
                       to db-instance. if this value is not specified, all
                       events are returned.
                       Valid values: db-instance | db-parameter-group |
                                     db-security-group | db-snapshot
 -name                 Alias for -subscription_name
</pre>
<p>Returns a VM::EC2::DB::Event::Subscription object on success.</p> <h3>$option_grp = $ec2-&gt;create_option_group(%args)</h3>
<p>Creates a new Option Group. You can create up to 20 option groups.</p>
<p>Required arguments:</p>

<pre> -engine_name                     Specifies the name of the engine that this
                                  option group should be associated with.
 -major_engine_version            Specifies the major version of the engine
                                  that this option group should be associated
                                  with.
 -option_group_description        The description of the option group.
 -option_group_name               Specifies the name of the option group to be
                                  created.
                                  Constraints:
                                  * Must be 1 to 255 alphanumeric characters or
                                    hyphens
                                  * First character must be a letter
                                  * Cannot end with a hyphen or contain two
                                    consecutive hyphens
 -name                            Alias for -option_group_name
 -description                     Alias for -option_group_description
</pre>
<p>Returns a VM::EC2::DB::Option::Group object on success.</p> <h3>@versions = $ec2-&gt;describe_db_engine_versions(%args)</h3>
<p>All arguments are optional.</p>

<pre> -db_parameter_group_family       The specific DB Parameter Group family to
                                  return details for.
 -family                          Alias for -db_parameter_group_family
 -default_only                    Return only the default version of the
                                  specified engine or engine and major
                                  version combination (boolean).
 -engine                          Database engine to return.
 -engine_version                  Database engine version to return.
 -list_supported_character_sets   List supported charsets (boolean)
 -marker                          An optional pagination token provided by a previous
                                  request.  If specified, the response includes only
                                  records after the marker, up to the value specified by
                                  -max_records.
 -max_records                     The maximum number of records to include in the
                                  response.  If more records than the max exist,
                                  a marker token is included in the response.
</pre>
<p>Returns an array of VM::EC2::DB::Engine::Version objects.</p> <h3>@db_instances = $ec2-&gt;describe_db_instances(-db_instance_identifier =&gt; $id, -marker =&gt; $marker, -max_records =&gt; $integer)</h3>
<p>All arguments are optional.</p>

<pre> -db_instance_identifier    The user-supplied instance identifier. If this
                            parameter is specified, only information for the
                            specific DB Instance is returned.
 -marker                    An optional pagination token provided by a previous
                            request.  If specified, the response includes only
                            records after the marker, up to the value specified by
                            -max_records.
 -max_records               The maximum number of records to include in the
                            response.  If more records than the max exist,
                            a marker token is included in the response.
 -db_instance_id            alias for -db_instance_identifier
</pre>
<p>Returns an array of VM::EC2::DB::Instance objects if any exist.</p> <h3>@groups = $ec2-&gt;describe_db_parameter_groups(-db_parameter_group_name =&gt; $name, -marker =&gt; $marker, -max_records =&gt; $integer)</h3>
<p>All arguments are optional.</p>

<pre> -db_parameter_group_name   The name of the DB parameter group to describe.
 -marker                    An optional pagination token provided by a previous
                            request.  If specified, the response includes only
                            records after the marker, up to the value specified by
                            -max_records.
 -max_records               The maximum number of records to include in the
                            response.  If more records than the max exist,
                            a marker token is included in the response.
 -group_name                alias for -db_subnet_group_name
</pre>
<p>Returns an array of VM::EC2::DB::Parameter::Group objects if any exist.</p> <h3>@params = $ec2-&gt;describe_db_parameters(-db_parameter_group_name =&gt; $name, -source =&gt; $source, -marker =&gt; $marker, -max_records =&gt; $integer)</h3>
<p>Required arguments:</p>

<pre> -db_parameter_group_name   The name of the DB parameter group.
</pre>
<p>Optional arguments:</p>

<pre> -source                    The parameter types to return.
                            Valid values: user | system | engine-default
                            Default is all parameter types.
 -marker                    An optional pagination token provided by a previous
                            request.  If specified, the response includes only
                            records after the marker, up to the value specified by
                            -max_records.
 -max_records               The maximum number of records to include in the
                            response.  If more records than the max exist,
                            a marker token is included in the response.
</pre>
<p>Returns an array of VM::EC2::DB::Parameter objects.</p> <h3>@groups = $ec2-&gt;describe_db_security_groups(-db_security_group_name =&gt; $name, -marker =&gt; $marker, -max_records =&gt; $integer)</h3>
<p>All arguments are optional.</p>

<pre> -db_security_group_name    The name of the DB security group.
 -marker                    An optional pagination token provided by a previous
                            request.  If specified, the response includes only
                            records after the marker, up to the value specified by
                            -max_records.
 -max_records               The maximum number of records to include in the
                            response.  If more records than the max exist,
                            a marker token is included in the response.
 -group_name                alias for -db_security_group_name
</pre>
<p>Returns an array of VM::EC2::DB::SecurityGroup objects if any exist.</p> <h3>@snapshots = $ec2-&gt;describe_db_snapshots(%args)</h3>
<p>All arguments are optional.</p>

<pre> -db_instance_identifier    A DB Instance Identifier to retrieve the list of DB
                            snapshots for. Cannot be used in conjunction with
                            -db_snapshot_identifier.
                            This parameter is not case sensitive.
 -db_snapshot_identifier    A specific DB Snapshot Identifier to describe.
                            Cannot be used in conjunction with .
                            This value is stored as a lowercase string.
 -marker                    An optional pagination token provided by a previous
                            request.  If specified, the response includes only
                            records after the marker, up to the value specified by
                            -max_records.
 -max_records               The maximum number of records to include in the
                            response.  If more records than the max exist,
                            a marker token is included in the response.
 -snapshot_type             An optional snapshot type for which snapshots will
                            be returned. If not specified, the returned results
                            will include snapshots of all types.
 -db_instance_id            Alias for -db_instance_identifier
 -db_snapshot_id            Alias for -db_snapshot_identifier
</pre>
<p>Returns an array of VM::EC2:DB::Snapshot objects if any exist.</p> <h3>@groups = $ec2-&gt;describe_db_subnet_groups(-db_subnet_group_name =&gt; $name, -marker =&gt; $marker, -max_records =&gt; $integer)</h3>
<p>All arguments are optional.</p>

<pre> -db_subnet_group_name      The name of the DB Subnet Group to describe.
 -marker                    An optional pagination token provided by a previous
                            request.  If specified, the response includes only
                            records after the marker, up to the value specified by
                            -max_records.
 -max_records               The maximum number of records to include in the
                            response.  If more records than the max exist,
                            a marker token is included in the response.
 -group_name                alias for -db_subnet_group_name
</pre>
<p>Returns an array of VM::EC2::DB::Subnet::Group objects if any exist.</p> <h3>@params = $ec2-&gt;describe_engine_default_parameters(%args)</h3>
<p>Required arguments:</p>

<pre> -db_parameter_group_family    The name of the DB Parameter Group Family.
 -family                       Alias for -db_parameter_group_family
</pre>
<p>Returns an array of VM::EC2::DB::Parameter objects.</p> <h3>@categories = $ec2-&gt;describe_event_categories(-source_type =&gt; $type)</h3>
<p>Optional argument:</p>

<pre> -source_type         The type of source that will be generating the events.
                      Valid values: db-instance | db-parameter-group |
                       db-security-group | db-snapshot
</pre>
<p>Returns an array of VM::EC2::DB::Event::Category objects</p> <h3>@subs = $ec2-&gt;describe_event_subscriptions(-subscription_name =&gt; $name)</h3>
<p>Optional argument:</p>

<pre> -subscription_name       The name of the RDS event notification subscription.
</pre>
<p>Returns an array of VM::EC2::DB::Event::Subscription object.</p> <h3>@events = $ec2-&gt;describe_events(%args)</h3>
<p>All arguments are optional but some conditions apply.</p>

<pre> -duration                The number of minutes to retrieve events for.
 -end_time                The end of the time interval for which to retrieve
                          events, specified in ISO 8601 format.
                          For more information on ISO 8601, visit:
                          http://en.wikipedia.org/wiki/ISO_8601
 -event_categories        A string or arrayref of event categories that trigger
                          notifications for a event notification subscription.
 -source_identifier       The identifier of the event source for which events
                          will be returned. If not specified, then all sources
                          are included in the response.
 -source_type             The event source to retrieve events for. If no value
                          is specified, all events are returned.
                          REQUIRED if -source_identifier is provided.
                          If 'DBInstance', then a DBInstanceIdentifier must be
                          supplied in -source_identifier.
                          If 'DBSecurityGroup', a DBSecurityGroupName must be
                          supplied in -source_identifier.
                          If 'DBParameterGroup', a DBParameterGroupName must be
                          supplied in -source_identifier.
                          If 'DBSnapshot', a DBSnapshotIdentifier must be
                          supplied in -source_identifier.
 -start_time              The beginning of the time interval to retrieve events
                          for, specified in ISO 8601 format.
                          For more information on ISO 8601, visit:
                          http://en.wikipedia.org/wiki/ISO_8601
</pre>
<p>Returns an array of VM::EC2::DB::Event objects.</p> <h3>@options = $ec2-&gt;describe_option_group_options(-engine_name =&gt; $name, -major_engine_version =&gt; $version)</h3>
<p>Describes all available options for a particular database engine.</p>
<p>Required arguments:</p>

<pre> -engine_name                 Database engine to describe options for.
</pre>
<p>Optional arguments:</p>

<pre> -major_engine_version        If specified, filters the results to include only
                              options for the specified major engine version.
</pre>
<p>Returns an array of VM::EC2::DB::Option::Group::Option objects.</p> <h3>@groups = $ec2-&gt;describe_option_groups(-engine_name =&gt; $name, -major_engine_version =&gt; $version, -option_group_name =&gt; $og_name)</h3>
<p>Describes the available option groups.</p>
<p>All arguments are optional.</p>

<pre> -engine_name                 Database engine to describe options for.
 -major_engine_version        If specified, filters the results to include only
                              options for the specified major engine version.
 -option_group_name           The name of the option group to describe. Cannot
                              be supplied together with -engine_name or
                              -major_engine_version.
</pre>
<p>Returns an array of VM::EC2::DB::Option::Group objects.</p> <h3>@options = $ec2-&gt;describe_orderable_db_instance_options(%args)</h3>
<p>Describe the different RDS instances that can be launched.</p>
<p>Required arguments:</p>

<pre> -engine                 The name of the engine to retrieve DB Instance options
                         for.
</pre>
<p>Optional arguments:</p>

<pre> -db_instance_class      The DB Instance class (size) filter value.
 -engine_version         The engine version filter value.
 -license_model          The license model filter value.
 -vpc                    The VPC filter value. (boolean)
</pre>
<p>Returns an array of VM::EC2::DB::Instance::OrderableOption objects.</p> <h3>@instances = $ec2-&gt;describe_reserved_db_instances(%args)</h3>
<p>Returns information about reserved DB Instances for the account, or about a specific reserved DB Instance.</p>
<p>All arguments are optional:</p>

<pre> -db_instance_class                     The DB Instance class (size) filter.
 -duration                              The duration filter value, specified in
                                        years or seconds.
                                        Valid values: 1 | 3 | 31536000 | 94608000
 -multi_az                              The Multi-AZ filter value. (boolean)
 -offering_type                         The offering type filter value.
                                        Valid Values: &quot;Light Utilization&quot; |
                                         &quot;Medium Utilization&quot; |
                                         &quot;Heavy Utilization&quot;
 -product_description                   The product description filter value.
 -reserved_db_instance_id               The reserved DB Instance identifier filter value.
 -reserved_db_instances_offering_id     The offering identifier filter value.
</pre>
<p>Returns an array of VM::EC2::DB::Reserved::Instance objects.</p> <h3>@offerings = $ec2-&gt;describe_reserved_db_instances_offerings(%args)</h3>
<p>Lists available reserved DB Instance offerings.</p>
<p>All arguments are optional:</p>

<pre> -db_instance_class                     The DB Instance class (size) filter.
 -duration                              The duration filter value, specified in
                                        years or seconds.
                                        Valid values: 1 | 3 | 31536000 | 94608000
 -multi_az                              The Multi-AZ filter value. (boolean)
 -offering_type                         The offering type filter value.
                                        Valid Values: &quot;Light Utilization&quot; |
                                         &quot;Medium Utilization&quot; |
                                         &quot;Heavy Utilization&quot;
 -product_description                   The product description filter value.
 -reserved_db_instance_id               The reserved DB Instance identifier filter value.
 -reserved_db_instances_offering_id     The offering identifier filter value.
</pre>
<p>Returns an array of VM::EC2::DB::Reserved::Instance objects.</p> <h3>$log = $ec2-&gt;download_db_log_file_portion(%args)</h3>
<p>Downloads the last line of the specified log file.</p>
<p>All arguments are optional:</p>

<pre> -db_instance_identifier                The DB Instance class (size) filter.
 -log_file_name                         The name of the log file to be downloaded.
 -marker                                The pagination token provided in the previous
                                        request. If this parameter is specified the
                                        response includes only records beyond the marker,
                                        up to MaxRecords.
 -number_of_lines                       The number of lines remaining to be downloaded.
</pre>
<p>Returns a VM::EC2::DB::LogFilePortion object.</p> <h3>%tags = $ec2-&gt;list_tags_for_resource(-resource_name =&gt; $name)</h3>
<p>Lists all tags on a DB Instance or Snapshot.</p>
<p>Arguments:</p>

<pre> -resource_name         The name of the resource to list tags for.
</pre>
<p>Returns a hash or hashref of tags.</p> <h3>$db_instance = $ec2-&gt;modify_db_instance(%args)</h3>
<p>Modify settings for a DB Instance. You can change one or more database configuration parameters by specifying these parameters and the new values in the request.</p>
<p>Required arguments:</p>

<pre> -db_instance_identifier               The DB Instance identifier.
</pre>
<p>Optional arguments:</p>

<pre> -allocated_storage                    The new storage capacity of the RDS instance. Changing this
                                       parameter does not result in an outage and the change is
                                       applied during the next maintenance window unless the
                                       -apply_immediately parameter is set to true for this request.
                                       MySQL:
                                        * Must be an integer from 5 to 1024.
                                        * Value supplied must be at least 10% greater than the
                                          current value. Values that are not at least 10% greater
                                          than the existing value are rounded up so that they are
                                          10% greater than the current value.
                                       Oracle:
                                        * Must be an integer from 10 to 1024.
                                        * Value supplied must be at least 10% greater than the
                                          current value. Values that are not at least 10% greater
                                          than the existing value are rounded up so that they are
                                          10% greater than the current value.
                                       SQL Server:
                                        * CANNOT BE MODIFIED
 -allow_major_version_upgrade          Indicates that major version upgrades are allowed. Changing
                                       this parameter does not result in an outage and the change is
                                       asynchronously applied as soon as possible.
                                       Constraints: This parameter must be set to true when
                                       specifying a value for the -engine_version argument that is
                                       a different major version than the DB Instance's current
                                       version.
 -apply_immediately                    Specifies whether or not the modifications in this request
                                       and any pending modifications are asynchronously applied as
                                       soon as possible, regardless of the
                                       -preferred_maintenance_window setting for the DB Instance.
                                       If this parameter is passed as false, changes to the DB
                                       Instance are applied on the next reboot_db_instance() call,
                                       the next maintenance reboot, or the next failure reboot,
                                       whichever occurs first. See each parameter to determine when
                                       a change is applied.  Default is false.
 -auto_minor_version_upgrade           Indicates that minor engine upgrades will be applied
                                       automatically to the DB Instance during the maintenance
                                       window.  Changing this parameter does not result in an outage
                                       except in the following case and the change is asynchronously
                                       applied as soon as possible. An outage will result if this
                                       parameter is set to true during the maintenance window, and a
                                       newer minor version is available, and RDS has enabled auto
                                       patching for that engine version.  (Boolean)
 -backup_retention_period              The number of days for which automated backups are retained.
                                       Setting this parameter to a positive number enables backups.
                                       Setting this parameter to 0 disables automated backups.
                                       Default: Existing setting
                                       Constraints:
                                        * Must be a value from 0 to 8
                                        * Cannot be set to 0 if the DB Instance is a master instance
                                          with read replicas
 -db_instance_class                    The new compute and memory capacity of the DB Instance.
                                       To determine the available classes, use the
                                       describe_orderable_db_instance_options() call.
                                       Passing a value for this parameter causes an outage during
                                       the change and is applied during the next maintenance window,
                                       unless the -apply_immediately argument is specified as true
                                       for this request.
                                       Valid values:
                                       db.t1.micro | db.m1.small | db.m1.medium | db.m1.large |
                                       db.m1.xlarge | db.m2.xlarge |db.m2.2xlarge | db.m2.4xlarge
 -db_parameter_group_name              The name of the DB Parameter Group to apply to this DB Instance.
                                       Changing this parameter does not result in an outage and the
                                       change is applied during the next maintenance window unless the
                                       -apply_immediately argument is set to true for this request.
                                       Default: Existing setting.
                                       Constraints:
                                       * Must be 1 to 255 alphanumeric characters
                                       * First character must be a letter.
                                       * Cannot end with a hyphen or contain two consecutive
                                         hyphens
 -db_security_groups                   An arrayref of DB Security Groups to authorize on this DB
                                       Instance.  Changing this parameter does not result in an outage
                                       and the change is asynchronously applied as soon as possible.
 -engine_version                       The version number of the database engine to upgrade to.
                                       Changing this parameter results in an outage and the change is
                                       applied during the next maintenance window unless the
                                       -apply_immediately parameter is set to true for this request.
                                       For major version upgrades, if a nondefault DB Parameter Group is
                                       currently in use, a new DB Parameter Group in the DB Parameter
                                       Group Family for the new engine version must be specified. The
                                       new DB Parameter Group can be the default for that DB Parameter
                                       Group Family.
 -iops                                 The new Provisioned IOPS (I/O operations per second) value for
                                       the RDS instance. Changing this parameter does not result in an
                                       outage and the change is applied during the next maintenance
                                       window unless the -apply_immediately argument is set to true for
                                       this request.
                                       Default: Existing setting.
                                       Constraints:
                                       * Value supplied must be at least 10% greater than the current
                                         value. Values that are not at least 10% greater than the
                                         existing value are rounded up so that they are 10% greater than
                                         the current value.
 -master_user_password                 The new password for the master database user. Can be any
                                       printable ASCII character except &quot;/&quot;, &quot;\&quot;, or &quot;@&quot;.
                                       Changing this parameter does not result in an outage and the
                                       change is asynchronously applied as soon as possible. Between the
                                       time of the request and the completion of the request, the
                                       MasterUserPassword element exists in the PendingModifiedValues
                                       element of the operation response.
                                       Constraints:
                                        * MySQL:  Must contain from 8 to 41 alphanumeric characters.
                                        * Oracle: Must contain from 8 to 30 alphanumeric characters.
                                        * SQL Server: Must contain from 8 to 128 alphanumeric
                                          characters.
 -multi_az                             Specifies if the DB Instance is a Multi-AZ deployment.
                                       Changing this parameter does not result in an outage and the
                                       change is applied during the next maintenance window unless
                                       the -apply_immediately argument is set to true for this request.
                                       (Boolean)
                                       Constraints:
                                       * Cannot be specified if the DB Instance is a read replica.
 -new_db_instance_identifier           The new DB Instance identifier for the DB Instance when renaming
                                       a DB Instance. This value is stored as a lowercase string.
                                       Constraints:
                                        * Must contain from 1 to 63 alphanumeric characters or
                                          hyphens (1 to 15 for SQL Server).
                                        * First character must be a letter.
                                        * Cannot end with a hyphen or contain two consecutive
                                          hyphens.
 -option_group_name                    Indicates that the DB Instance should be associated
                                       with the specified option group.  Changing this parameter does
                                       not result in an outage except in the following case and the
                                       change is applied during the next maintenance window unless the
                                       -apply_immediately argument is set to true for this request. If
                                       the parameter change results in an option group that enables OEM,
                                       this change can cause a brief (sub-second) period during which
                                       new connections are rejected but existing connections are not
                                       interrupted.
                                       Note that persistent options, such as the TDE_SQLServer option for
                                       Microsoft SQL Server, cannot be removed from an option group while
                                       DB instances are associated with the option group. Permanent options,
                                       such as the TDE option for Oracle Advanced Security TDE, cannot be
                                       removed from an option group, and that option group cannot be removed
                                       from a DB instance once it is associated with a DB instance.
 -preferred_backup_window              The daily time range during which automated backups are
                                       created if automated backups are enabled using the
                                       -backup_retention_period argument.
                                       Default: Default: A 30-minute window selected at random
                                       from an 8-hour block of time per region. The following
                                       list shows the time blocks for each region from which
                                       the default backup windows are assigned.
                                       * US-East (Northern Virginia) Region: 03:00-11:00 UTC
                                       * US-West (N. California, Oregon) Region: 06:00-14:00 UTC
                                       * EU (Ireland) Region: 22:00-06:00 UTC
                                       * Asia Pacific (Singapore) Region: 14:00-22:00 UTC
                                       * Asia Pacific (Tokyo) Region: 17:00-03:00 UTC
                                       Constraints:
                                        * Must be in the format hh24:mi-hh24:mi
                                        * Times in Universal Time Coordinated (UTC).
                                        * Must not conflict with the preferred maintenance window.
                                        * Must be at least 30 minutes.
 -preferred_maintenance_window         The weekly time range (in UTC) during which system
                                       maintenance can occur.
                                       Format: ddd:hh24:mi-ddd:hh24:mi
                                       Default: A 30-minute window selected at random from an 8-hour
                                       block of time per region, occurring on a random day of the
                                       week. The following list shows the time blocks for each
                                       region from which the default maintenance windows are
                                       assigned.
                                       * US-East (Northern Virginia) Region: 03:00-11:00 UTC
                                       * US-West (N. California, Oregon) Region: 06:00-14:00 UTC
                                       * EU (Ireland) Region: 22:00-06:00 UTC
                                       * Asia Pacific (Singapore) Region: 14:00-22:00 UTC
                                       * Asia Pacific (Tokyo) Region: 17:00-03:00 UTC
                                       Valid Days: Mon, Tue, Wed, Thu, Fri, Sat, Sun
                                       Constraints: Minimum 30-minute window.
 -vpc_security_group_ids               A list of EC2 VPC Security Groups to associate with this
                                       DB Instance.  This change is asynchronously applied as soon
                                       as possible.
</pre>
<p>This method returns a VM::EC2::DB:Instance object.</p> <h3>$group_name = $ec2-&gt;modify_db_parameter_group(-db_parameter_group_name =&gt; $group, -parameters =&gt; \@parms)</h3>
<p>Modifies the parameters of a DB Parameter Group.</p>
<p>Note: The immediate method can be used only for dynamic parameters; the pending-reboot method can be used with MySQL and Oracle DB Instances for either dynamic or static parameters. For Microsoft SQL Server DB Instances, the pending-reboot method can be used only for static parameters.</p>
<p>Required arguments:</p>

<pre> -db_parameter_group_name             The name of the DB Parameter Group.
                                      Constraints:
                                      * Must be the name of an existing DB Parameter Group
                                      * Must be 1 to 255 alphanumeric characters
                                      * First character must be a letter
                                      * Cannot end with a hyphen or contain two consecutive hyphens
 -parameters                          An arrayref of hashes containing parameter names, values,
                                      and the apply method for the parameter update. At least one
                                      parameter name, value, and apply method must be supplied;
                                      subsequent arguments are optional. A maximum of 20 parameters
                                      may be modified in a single request.
                                      The hash keys must be: ParameterName, ParameterValue, ApplyMethod
                                      ie:
                                      [ { ParameterName =&gt; 'db_block_checking',
                                          ParameterValue =&gt; 'FULL',
                                          ApplyMethod =&gt; 'immediate' } ]
 -name                                Alias for -db_parameter_group_name
</pre>
<p>Returns the DB Parameter Group name on success.</p> <h3>$subnet_group = $ec2-&gt;modify_db_subnet_group(%args)</h3>
<p>Modifies an existing DB subnet group. DB subnet groups must contain at least one subnet in at least two AZs in the region.</p>
<p>Required arguments:</p>

<pre> -db_subnet_group_name                The name for the DB Subnet Group.
 -subnet_ids                          An arrayref of EC2 Subnet IDs for the DB Subnet Group.
</pre>
<p>Optional arguments:</p>

<pre> -db_subnet_group_description         The description for the DB Subnet Group.
</pre>
<p>Returns VM::EC2::DB::Subnet::Group object on success.</p> <h3>$event_sub = $ec2-&gt;modify_event_subscription(%args)</h3>
<p>Modifies an existing RDS event notification subscription. Note that you cannot modify the source identifiers using this call; to change source identifiers for a subscription, use the <b>add_source_identifier_to_subscription()</b> and <b>remove_source_identifier_from_subscription()</b> calls.</p>
<p>Required arguments:</p>

<pre> -subscription_name                   The name of the RDS event notification subscription.
</pre>
<p>Optional arguments:</p>

<pre> -enabled                             Boolean value; set to true to activate the subscription.
 -event_categories                    An arrayref of event categories for a -source_type to
                                      subscribe to.  A list of the categories for a given
                                      -source_type can be seen in the Events topic in the Amazon
                                      RDS User Guide or by using the describe_event_categories()
                                      call.
 -sns_topic_arn                       The Amazon Resource Name (ARN) of the SNS topic created for 
                                      event notification. The ARN is created by Amazon SNS when 
                                      a topic is created and subscribed to.
 -source_type                         The type of source that will be generating the events.
                                      For example, to be notified of events generated by a DB
                                      instance, set this parameter to db-instance. if this value is
                                      not specified, all events are returned.
                                      Valid values: db-instance | db-parameter-group | 
                                                    db-security-group | db-snapshot
</pre>
<p>Returns a VM::EC2::DB::Event::Subscription object on success.</p> <h3>$option_group = $ec2-&gt;modify_option_group(%args)</h3>
<p>Modifies an existing Option Group.</p>
<p>Required arguments:</p>

<pre> -option_group_name                   The name of the option group to be modified.
</pre>
<p>Optional arguments:</p>

<pre> -apply_immediately                   Indicates whether the changes should be applied immediately,
                                      or during the next maintenance window for each instance
                                      associated with the Option Group. (Boolean)
 -options_to_include                  An arrayref of hashes containing OptionName and other available
                                      options.
                                      Available options are: DBSecurityGroupMemberships, OptionName,
                                      OptionSettings, Port, VpcSecurityGroupMemberships
                                      OptionName and Port must be provided as scalars.
                                      DBSecurityGroupMemberships, VpcSecurityGroupMemberships must
                                      be provided as arrayrefs.
                                      OptionSettings must be a hashref of Name =&gt; Value pairs.
                                      ie:
                                         [ { OptionName =&gt; 'OEM',
                                             DBSecurityGroupMemberships =&gt; [ 'mygroup' ],
                                             Port =&gt; 1158 },
                                           { OptionName =&gt; 'NATIVE_NETWORK_ENCRYPTION',
                                             OptionSettings =&gt; {
                                                 'SQLNET.ENCRYPTION_SERVER' =&gt; 'REQUIRED',
                                                 'SQLNET.CRYPTO_CHECKSUM_SERVER' =&gt; 'REQUIRED' } } ]
 -options_to_remove                   A string or arrayref containing the containing the option(s) to
                                      remove.
                                      ie:
                                         [ 'OEM', 'NATIVE_NETWORK_ENCRYPTION' ]
                                      or
                                         'OEM'
</pre>
<p>Returns a VM::EC2::DB::Option::Group object on success.</p> <h3>$db_instance = $ec2-&gt;promote_read_replica(%args)</h3>
<p>Promotes a Read Replica DB Instance to a standalone DB Instance.</p>
<p>Required arguments:</p>

<pre> -db_instance_identifier              The DB Instance identifier. This value is stored as a
                                      lowercase string.
                                      Constraints:
                                      * Must be the identifier for an existing Read Replica DB
                                        Instance
                                      * Must contain from 1 to 63 alphanumeric characters or
                                        hyphens
                                      * First character must be a letter
                                      * Cannot end with a hyphen or contain two consecutive hyphens
</pre>
<p>Optional arguments:</p>

<pre> -backup_retention_period             The daily time range during which automated backups are
                                      created if automated backups are enabled.
 -preferred_backup_window             The daily time range during which automated backups are
                                      created if automated backups are enabled using the
                                      -backup_retention_period argument.
                                      Default: Default: A 30-minute window selected at random
                                      from an 8-hour block of time per region. The following
                                      list shows the time blocks for each region from which
                                      the default backup windows are assigned.
                                      * US-East (Northern Virginia) Region: 03:00-11:00 UTC
                                      * US-West (N. California, Oregon) Region: 06:00-14:00 UTC
                                      * EU (Ireland) Region: 22:00-06:00 UTC
                                      * Asia Pacific (Singapore) Region: 14:00-22:00 UTC
                                      * Asia Pacific (Tokyo) Region: 17:00-03:00 UTC
                                      Constraints:
                                       * Must be in the format hh24:mi-hh24:mi
                                       * Times in Universal Time Coordinated (UTC).
                                       * Must not conflict with the preferred maintenance window.
                                       * Must be at least 30 minutes.
</pre>
<p>Returns a VM::EC2::DB::Instance object on success.</p> <h3>$reserved_db = $ec2-&gt;purchase_reserved_db_instances_offering(%args)</h3>
<p>Purchases a reserved DB Instance offering.</p>
<p>Required arguments:</p>

<pre> -reserved_db_instances_offering_id   The ID of the Reserved DB Instance offering to purchase.
                                      ie: 438012d3-4052-4cc7-b2e3-8d3372e0e706
</pre>
<p>Optional arguments:</p>

<pre> -db_instance_count                   The number of instances to reserve.  Default: 1
 -reserved_db_instance_id             Customer-specified identifier to track this reservation.
                                      ie: myreservationID
</pre>
<p>Returns a VM::EC2::DB::Reserved::Instance object on success.</p> <h3>$db_instance = $ec2-&gt;reboot_db_instance(-db_instance_identifier =&gt; $id, -force_failover =&gt; $boolean)</h3>
<p>Reboots a previously provisioned RDS instance. This API results in the application of modified DBParameterGroup parameters with ApplyStatus of pending-reboot to the RDS instance. This action is taken as soon as possible, and results in a momentary outage to the RDS instance during which the RDS instance status is set to rebooting. If the RDS instance is configured for MultiAZ, it is possible that the reboot will be conducted through a failover. A DBInstance event is created when the reboot is completed.</p>
<p>Required arguments:</p>

<pre> -db_instance_identifier              The DB Instance identifier.
</pre>
<p>Optional arguments:</p>

<pre> -force_failover                      When true, the reboot will be conducted through a MultiAZ
                                      failover.
                                      Constraints:
                                      * You cannot specify true if the instance is not configured
                                        for MultiAZ.
</pre>
<p>Returns a VM::EC2::DB::Instance object on success.</p> <h3>$event_sub = $ec2-&gt;remove_source_identifier_from_subscription(-source_identifier =&gt; $id, -subscription_name =&gt; $name)</h3>
<p>Removes a source identifier from an existing RDS event notification subscription.</p>
<p>Required arguments:</p>

<pre> -source_identifier                   The source identifier to be removed from the subscription,
                                      such as the DB instance identifier for a DB instance or the
                                      name of a security group.
 -subscription_name                   The name of the RDS event notification subscription to remove
                                      a source identifier from.
</pre>
<p>Returns a VM::EC2::DB::Event::Subscription object on success.</p> <h3>$ec2-&gt;remove_tags_from_resource(-resource_name =&gt; $name, -tags =&gt; \@tags)</h3>
<p>Remove metadata tags from a resource.</p>
<p>Required arguments:</p>

<pre> -resource_name     The Amazon RDS resource the tags will be removed from.  This value is an Amazon
                    Resource Name (ARN).  For information about creating an ARN, see Constructing
                    an RDS Amazon Resource Name (ARN) at:
                    http://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.html#USER_Tagging.ARN
 -tags              hashref or arrayref of hashrefs containing tag Key/Value pairs
</pre>
<p>This method does not return a value but will raise an error if unsuccessful.</p> <h3>$name = $ec2-&gt;reset_db_parameter_group(%args)</h3>
<p>Modifies the parameters of a DB parameter group to the engine/system default value. To reset specific parameters, submit a hashref of the following: ParameterName and ApplyMethod. To reset the entire DB parameter group, set the -reset_all_parameters argument to true. When resetting the entire group, dynamic parameters are updated immediately and static parameters are set to pending-reboot to take effect on the next DB instance restart or after issuing a <b>reboot_db_instance()</b>.</p>
<p>Required arguments:</p>

<pre> -db_parameter_group_name             The name of the DB Parameter Group. 
                                      Constraints:
                                      * Must be the name of an existing DB Parameter Group
                                      * Must be 1 to 255 alphanumeric characters
                                      * First character must be a letter
                                      * Cannot end with a hyphen or contain two consecutive hyphens
</pre>
<p>Conditional arguments:</p>

<pre> -parameters                          An arrayref of hashes containing parameter names and the apply 
                                      method for the parameter update. 
                                      The hash keys must be: ParameterName and ApplyMethod
                                      ie:
                                         [ { ParameterName =&gt; 'max_user_connections',
                                             ApplyMethod =&gt; 'pending-reboot' },
                                           { ParameterName =&gt; 'max_allowed_packet',
                                             ApplyMethod =&gt; 'immediate' } ]
 -reset_all_parameters                Reset all parameters in the DB parameter group to default
                                      values.  Boolean, default is true.
</pre>
<p>Returns the name of the DB parameter group.</p> <h3>$db_instance = $ec2-&gt;restore_db_instance_from_db_snapshot(%args)</h3>
<p>Creates a new DB instance from a DB snapshot. The target database is created from the source database restore point with the same configuration as the original source database, except that the new RDS instance is created in the default security group.</p>
<p>Required arguments:</p>

<pre> -db_instance_identifier               The DB Instance identifier. 
                                       Constraints:
                                        * Must contain from 1 to 63 alphanumeric characters or
                                          hyphens (1 to 15 for SQL Server).
                                        * First character must be a letter.
                                        * Cannot end with a hyphen or contain two consecutive
                                          hyphens.
 -db_snapshot_identifier               The identifier for the DB snapshot.
                                       Constraints:
                                       * Must contain 1 to 255 alphanumeric characters or hyphens
                                       * First character must be a letter
                                       * Cannot end with a hyphen or contain two consecutive hyphens
</pre>
<p>Optional arguments:</p>

<pre> -auto_minor_version_upgrade           Indicates that minor engine upgrades will be applied
                                       automatically to the DB Instance during the maintenance
                                       window.  (Boolean).  Default: true
 -availability_zone                    The EC2 Availability Zone that the database instance will
                                       be created in.
                                       Default: A random, system-chosen Availability Zone in the
                                                endpoint's region.
                                       Constraint:  Cannot specify if -multi_az is true
 -db_instance_class                    The compute and memory capacity of the DB Instance.
                                       db.t1.micro | db.m1.small | db.m1.medium | db.m1.large |
                                       db.m1.xlarge | db.m2.xlarge |db.m2.2xlarge | db.m2.4xlarge
 -db_name                              The database name for the restored DB instance.
                                       NOTE: Does not apply to MySQL engine.
 -db_subnet_group_name                 A DB Subnet Group to associate with this DB Instance.
                                       If not specified, then it is a non-VPC DB instance.
 -engine                               The name of the database engine to be used for this
                                       instance.
                                       Default is that of source.
                                       Valid values:  MySQL | oracle-se1 | oracle-se | oracle-ee |
                                        sqlserver-ee | sqlserver-se | sqlserver-ex | sqlserver-web
 -iops                                 The amount of Provisioned IOPS initially allocated.
                                       Must be an integer greater than 1000
 -license_model                        License model information for this DB Instance.
                                       Valid values: license-included |
                                                     bring-your-own-license |
                                                     general-public-license
 -multi_az                             Specifies if the DB Instance is a Multi-AZ deployment.
                                       You cannot set the -availability_zone argument if the
                                       -multi_az argument is set to true.
 -option_group_name                    Indicates that the DB Instance should be associated
                                       with the specified option group.
 -port                                 The port number on which the database accepts
                                       connections.
                                       MySQL:
                                        * Default: 3306, Valid values: 1150-65535
                                       Oracle:
                                        * Default: 1521, Valid values: 1150-65535
                                       Oracle:
                                        * Default: 1433, Valid values: 1150-65535 except
                                          1434 and 3389.
 -publicly_accessible                  Specifies the accessibility options for the DB instance. A
                                       value of true specifies an Internet-facing instance with a
                                       publicly resolvable DNS name, which resolves to a public IP
                                       address. A value of false specifies an internal instance with
                                       a DNS name that resolves to a private IP address.
                                       Default: The default behavior varies depending on whether a
                                       VPC has been requested or not. The following list shows the 
                                       default behavior in each case.
                                       * DefaultVPC:true
                                       * VPC:false
                                       If no DB subnet group has been specified as part of the
                                       request and the -publicly_accessible value has not been set,
                                       the DB instance will be publicly accessible. If a specific DB
                                       subnet group has been specified as part of the request and
                                       the PubliclyAccessible value has not been set, the DB
                                       instance will be private.
 -tags                                 hashref or arrayref of hashrefs containing Key/Value pairs
</pre> <h3>$db_instance = $ec2-&gt;restore_db_instance_to_point_in_time(%args)</h3>
<p>Restores a DB instance to an arbitrary point-in-time. Users can restore to any point in time before the latestRestorableTime for up to backupRetentionPeriod days. The target database is created from the source database with the same configuration as the original database except that the DB instance is created with the default DB security group.</p>
<p>Required arguments:</p>

<pre> -source_db_instance_identifier      The identifier of the source DB instance from which to restore.
                                     Constraints: Must be the identifier of an existing DB Instance 
 -target_db_instance_identifier      The name of the new database instance to be created.
                                     Constraints:
                                     * Must contain from 1 to 63 alphanumeric characters or hyphens
                                     * First character must be a letter
                                     * Cannot end with a hyphen or contain two consecutive hyphens
</pre>
<p>Optional arguments:</p>

<pre> -auto_minor_version_upgrade           Indicates that minor engine upgrades will be applied
                                       automatically to the DB Instance during the maintenance
                                       window.  (Boolean).  Default: true
 -availability_zone                    The EC2 Availability Zone that the database instance will
                                       be created in.
                                       Default: A random, system-chosen Availability Zone in the
                                                endpoint's region.
                                       Constraint:  Cannot specify if -multi_az is true
 -db_instance_class                    The compute and memory capacity of the DB Instance.
                                       db.t1.micro | db.m1.small | db.m1.medium | db.m1.large |
                                       db.m1.xlarge | db.m2.xlarge |db.m2.2xlarge | db.m2.4xlarge
 -db_name                              The database name for the restored DB instance.
                                       NOTE: Does not apply to MySQL engine.
 -db_subnet_group_name                 A DB Subnet Group to associate with this DB Instance.
                                       If not specified, then it is a non-VPC DB instance.
 -engine                               The name of the database engine to be used for this
                                       instance.
                                       Default is that of source.
                                       Valid values:  MySQL | oracle-se1 | oracle-se | oracle-ee |
                                        sqlserver-ee | sqlserver-se | sqlserver-ex | sqlserver-web
 -iops                                 The amount of Provisioned IOPS initially allocated.
                                       Must be an integer greater than 1000
 -license_model                        License model information for this DB Instance.
                                       Valid values: license-included |
                                                     bring-your-own-license |
                                                     general-public-license
 -multi_az                             Specifies if the DB Instance is a Multi-AZ deployment.
                                       You cannot set the -availability_zone argument if the
                                       -multi_az argument is set to true.
 -option_group_name                    Indicates that the DB Instance should be associated
                                       with the specified option group.
 -port                                 The port number on which the database accepts
                                       connections.
                                       MySQL:
                                        * Default: 3306, Valid values: 1150-65535
                                       Oracle:
                                        * Default: 1521, Valid values: 1150-65535
                                       Oracle:
                                        * Default: 1433, Valid values: 1150-65535 except
                                          1434 and 3389.
 -publicly_accessible                  Specifies the accessibility options for the DB instance. A
                                       value of true specifies an Internet-facing instance with a
                                       publicly resolvable DNS name, which resolves to a public IP
                                       address. A value of false specifies an internal instance with
                                       a DNS name that resolves to a private IP address.
                                       Default: The default behavior varies depending on whether a
                                       VPC has been requested or not. The following list shows the 
                                       default behavior in each case.
                                       * DefaultVPC:true
                                       * VPC:false
                                       If no DB subnet group has been specified as part of the
                                       request and the -publicly_accessible value has not been set,
                                       the DB instance will be publicly accessible. If a specific DB
                                       subnet group has been specified as part of the request and
                                       the PubliclyAccessible value has not been set, the DB
                                       instance will be private.
 -restore_time                         The date and time to restore from.
                                       Valid Values: Value must be a UTC time
                                       Constraints:
                                       * Must be prior the latest restorable time for the DB
                                         instance
                                       * Cannot be specified if -use_latest_restorable_time
                                         parameter is true
                                       Example: 2009-09-07T23:45:00Z
 -tags                                 hashref or arrayref of hashrefs containing Key/Value pairs
 -use_latest_restorable_time           Specifies if the DB instance is restored from the latest
                                       backup time.
                                       Boolean, default is false.
                                       Constraints: Cannot be specified if -restore_time parameter
                                       is provided.
</pre> <h3>$sg = $ec2-&gt;revoke_db_security_group_ingress(%args)</h3>
<p>Revokes ingress from a DBSecurityGroup for previously authorized IP ranges or EC2 or VPC Security Groups.</p>
<p>Required arguments:</p>

<pre> -db_security_group_name          The name of the DB Security Group to revoke authorization from.
</pre>
<p>Optional arguments:</p>

<pre> -cidrip                          The IP range to revoke.  Must be a valid CIDR range.
                                  Security group parameters cannot be specified if -cidrip is
                                  specified.
 -ec2_security_group_id           ID of the EC2 Security Group to revoke access from.
                                  For VPC DB security groups, this must be provided.
 -ec2_security_group_name         Name of the EC2 Security Group to revoke access from.
 -ec2_security_group_owner_id     AWS Account Number of the owner of the EC2 Security Group
                                  specified in the -ec2_security_group_name parameter.
</pre>
<p>Returns a VM::EC2::DB::SecurityGroup object.</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&lt;gt&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
