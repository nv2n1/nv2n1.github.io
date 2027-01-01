---
title: "dsctl(8)"
name: "dsctl"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dsctl/"
description: "dsctl"
---

<p>dsctl</p> <h2>SYNOPSIS</h2>
<pre><code>dsctl [-h] [-v] [-j] [-l] [instance] {restart,start,stop,status,remove,db2index,db2bak,db2ldif,dbverify,bak2db,ldif2db,backups,ldifs,index-check,tls,healthcheck,get-nsstate,ldifgen,dsrc,cockpit,dblib,thread-pool} ...</code></pre><h2>POSITIONAL ARGUMENTS</h2>
<dl> 
<dt><b>dsctl</b> <i>restart</i></dt> 
<dd>Restart an instance of Directory Server, if it is running: else start it.</dd> 
<dt><b>dsctl</b> <i>start</i></dt> 
<dd>Start an instance of Directory Server, if it is not currently running</dd> 
<dt><b>dsctl</b> <i>stop</i></dt> 
<dd>Stop an instance of Directory Server, if it is currently running</dd> 
<dt><b>dsctl</b> <i>status</i></dt> 
<dd>Check running status of an instance of Directory Server</dd> 
<dt><b>dsctl</b> <i>remove</i></dt> 
<dd>Destroy an instance of Directory Server, and remove all data.</dd> 
<dt><b>dsctl</b> <i>db2index</i></dt> 
<dd>Initialise a reindex of the server database. The server must be stopped for this to proceed.</dd> 
<dt><b>dsctl</b> <i>db2bak</i></dt> 
<dd>Initialise a BDB backup of the database. The server must be stopped for this to proceed.</dd> 
<dt><b>dsctl</b> <i>db2ldif</i></dt> 
<dd>Initialise an LDIF dump of the database. The server must be stopped for this to proceed.</dd> 
<dt><b>dsctl</b> <i>dbverify</i></dt> 
<dd>Perform a db verification. You should only do this at direction of support</dd> 
<dt><b>dsctl</b> <i>bak2db</i></dt> 
<dd>Restore a BDB backup of the database. The server must be stopped for this to proceed.</dd> 
<dt><b>dsctl</b> <i>ldif2db</i></dt> 
<dd>Restore an LDIF dump of the database. The server must be stopped for this to proceed.</dd> 
<dt><b>dsctl</b> <i>backups</i></dt> 
<dd>List backup's found in the server's default backup directory</dd> 
<dt><b>dsctl</b> <i>ldifs</i></dt> 
<dd>List all the LDIF files located in the server's LDIF directory</dd> 
<dt><b>dsctl</b> <i>index-check</i></dt> 
<dd>Check for index ordering mismatches (parentid/ancestorid). The server must be stopped.</dd> 
<dt><b>dsctl</b> <i>tls</i></dt> 
<dd>Manage TLS certificates</dd> 
<dt><b>dsctl</b> <i>healthcheck</i></dt> 
<dd>Run a healthcheck report on a local Directory Server instance. This is a safe and read-only operation. Do not attempt to run this on a remote Directory Server as this tool needs access to local resources, otherwise the report may be inaccurate.</dd> 
<dt><b>dsctl</b> <i>get-nsstate</i></dt> 
<dd>Get the replication nsState in a human readable format <p>Replica DN: The DN of the replication configuration entry Replica Suffix: The replicated suffix Replica ID: The Replica identifier Gen Time The time the CSN generator was created Gen Time String: The time string of generator Gen as CSN: The generation CSN Local Offset: The offset due to the local clock being set back Local Offset String: The offset in a nice human format Remote Offset: The offset due to clock difference with remote systems Remote Offset String: The offset in a nice human format Time Skew: The time skew between this server and its replicas Time Skew String: The time skew in a nice human format Seq Num: The number of multiple csns within a second System Time: The local system time Diff in Seconds: The time difference in seconds from the CSN generator creation to now Diff in days/secs: The time difference broken up into days and seconds Endian: Little/Big Endian</p> </dd> 
<dt><b>dsctl</b> <i>ldifgen</i></dt> 
<dd>LDIF generator to make sample LDIF files for testing</dd> 
<dt><b>dsctl</b> <i>dsrc</i></dt> 
<dd>Manage the .dsrc file</dd> 
<dt><b>dsctl</b> <i>cockpit</i></dt> 
<dd>Enable the Cockpit interface/UI</dd> 
<dt><b>dsctl</b> <i>dblib</i></dt> 
<dd>database library (i.e bdb/lmdb) migration</dd> 
<dt><b>dsctl</b> <i>thread-pool</i></dt> 
<dd>Offline thread pool diagnostics read from the local mmap status file  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>restart'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] restart [-h]</p>
 <h2>COMMAND <i>'dsctl</i> <i>start'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] start [-h]</p>
 <h2>COMMAND <i>'dsctl</i> <i>stop'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] stop [-h]</p>
 <h2>COMMAND <i>'dsctl</i> <i>status'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] status [-h]</p>
 <h2>COMMAND <i>'dsctl</i> <i>remove'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] remove [-h] [--do-it]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>remove'</i></h2>
<dl> 
<dt><b>--do-it</b></dt> 
<dd>By default we do a dry run. This actually initiates the removal of the instance.  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>db2index'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] db2index [-h] [--attr ATTR] backend</p>

<dl> 
<dt><b>backend</b></dt> 
<dd>The backend to reindex. IE userRoot  </dd>
</dl> <h2>OPTIONS <i>'dsctl</i> <i>db2index'</i></h2>
<dl> 
<dt><b>--attr</b> <i>ATTR</i></dt> 
<dd>An attribute to reindex. IE: --attr member --attr cn ...  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>db2bak'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] db2bak [-h] [--watch] [archive]</p>

<dl> 
<dt><b>archive</b></dt> 
<dd>The destination for the archive. This will be created during the db2bak process.  </dd>
</dl> <h2>OPTIONS <i>'dsctl</i> <i>db2bak'</i></h2>
<dl> 
<dt><b>--watch</b></dt> 
<dd>Watch the status of the db2bak task  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>db2ldif'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] db2ldif [-h] [--replication] [--encrypted] [--watch] <br/> backend [ldif]</p>

<dl> 
<dt><b>backend</b></dt> 
<dd>The backend to output as an LDIF. IE userRoot  </dd> 
<dt><b>ldif</b></dt> 
<dd>The path to the ldif output location.  </dd>
</dl> <h2>OPTIONS <i>'dsctl</i> <i>db2ldif'</i></h2>
<dl> 
<dt><b>--replication</b></dt> 
<dd>Export replication information, suitable for importing on a new consumer or backups.  </dd> 
<dt><b>--encrypted</b></dt> 
<dd>Export encrypted attributes  </dd> 
<dt><b>--watch</b></dt> 
<dd>Watch the status of the db2ldif task  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>dbverify'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] dbverify [-h] backend</p>

<dl> 
<dt><b>backend</b></dt> 
<dd>The backend to verify. IE userRoot  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>bak2db'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] bak2db [-h] [--watch] archive</p>

<dl> 
<dt><b>archive</b></dt> 
<dd>The archive to restore. This will erase all current server databases.  </dd>
</dl> <h2>OPTIONS <i>'dsctl</i> <i>bak2db'</i></h2>
<dl> 
<dt><b>--watch</b></dt> 
<dd>Watch the status of the bak2db task  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>ldif2db'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] ldif2db [-h] [--encrypted] [--watch] backend ldif</p>

<dl> 
<dt><b>backend</b></dt> 
<dd>The backend to restore from an LDIF. IE userRoot  </dd> 
<dt><b>ldif</b></dt> 
<dd>The path to the ldif to import  </dd>
</dl> <h2>OPTIONS <i>'dsctl</i> <i>ldif2db'</i></h2>
<dl> 
<dt><b>--encrypted</b></dt> 
<dd>Import encrypted attributes  </dd> 
<dt><b>--watch</b></dt> 
<dd>Watch the status of the ldif2db task  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>backups'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] backups [-h] [--delete DELETE]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>backups'</i></h2>
<dl> 
<dt><b>--delete</b> <i>DELETE</i></dt> 
<dd>Delete backup directory  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>ldifs'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] ldifs [-h] [--delete DELETE]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>ldifs'</i></h2>
<dl> 
<dt><b>--delete</b> <i>DELETE</i></dt> 
<dd>Delete LDIF file  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>index-check'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] index-check [-h] [--fix] [backend]</p>

<dl> 
<dt><b>backend</b></dt> 
<dd>Backend to check. If not specified, all backends are checked.  </dd>
</dl> <h2>OPTIONS <i>'dsctl</i> <i>index-check'</i></h2>
<dl> 
<dt><b>--fix</b></dt> 
<dd>Fix mismatches by adjusting config to match on-disk data  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>tls'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] tls [-h] <br/> {list-ca,list-client-ca,show-server-cert,show-cert,generate-server-cert-csr,import-client-ca,import-ca,import-server-cert,import-server-key-cert,remove-cert,export-cert} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsctl tls'</i></h2>
<dl> 
<dt><b>dsctl tls</b> <i>list-ca</i></dt> 
<dd>list server certificate authorities including intermediates</dd> 
<dt><b>dsctl tls</b> <i>list-client-ca</i></dt> 
<dd>list client certificate authorities including intermediates</dd> 
<dt><b>dsctl tls</b> <i>show-server-cert</i></dt> 
<dd>Show the active server certificate that clients will see and verify</dd> 
<dt><b>dsctl tls</b> <i>show-cert</i></dt> 
<dd>Show a certificate's details referenced by it's nickname. This is analogous to certutil -L -d &lt;path&gt; -n &lt;nickname&gt;</dd> 
<dt><b>dsctl tls</b> <i>generate-server-cert-csr</i></dt> 
<dd>Generate a Server-Cert certificate signing request - the csr is then submitted to a CA for verification, and when signed you import with import-ca and import-server-cert</dd> 
<dt><b>dsctl tls</b> <i>import-client-ca</i></dt> 
<dd>Import a CA trusted to issue user (client) certificates. This is part of how client certificate authentication functions.</dd> 
<dt><b>dsctl tls</b> <i>import-ca</i></dt> 
<dd>Import a CA or intermediate CA for signing this servers certificates (aka Server-Cert). You should import all the CA's in the chain as required. PEM bundles are accepted</dd> 
<dt><b>dsctl tls</b> <i>import-server-cert</i></dt> 
<dd>Import a new Server-Cert after the csr has been signed from a CA.</dd> 
<dt><b>dsctl tls</b> <i>import-server-key-cert</i></dt> 
<dd>Import a new key and Server-Cert after having been signed from a CA. This is used if you have an external csr tool or a service like lets encrypt that generates PEM keys externally.</dd> 
<dt><b>dsctl tls</b> <i>remove-cert</i></dt> 
<dd>Delete a certificate from this database. This will remove it from acting as a CA, a client CA or the Server-Cert role.</dd> 
<dt><b>dsctl tls</b> <i>export-cert</i></dt> 
<dd>Export a certificate to PEM or DER/Binary format. PEM format is the default  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>tls</i> <i>list-ca'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] tls list-ca [-h]</p>
 <h2>COMMAND <i>'dsctl</i> <i>tls</i> <i>list-client-ca'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] tls list-client-ca [-h]</p>
 <h2>COMMAND <i>'dsctl</i> <i>tls</i> <i>show-server-cert'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] tls show-server-cert [-h] <br/> [--nickname NICKNAME]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>tls</i> <i>show-server-cert'</i></h2>
<dl> 
<dt><b>--nickname</b> <i>NICKNAME</i></dt> 
<dd>The nickname (friendly name) of the certificate to display if different than  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>tls</i> <i>show-cert'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] tls show-cert [-h] nickname</p>

<dl> 
<dt><b>nickname</b></dt> 
<dd>The nickname (friendly name) of the certificate to display  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>tls</i> <i>generate-server-cert-csr'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] tls generate-server-cert-csr <br/> [-h] [--subject SUBJECT] [--nickname NICKNAME] [alt_names ...]</p>

<dl> 
<dt><b>alt_names</b></dt> 
<dd>Certificate requests subject alternative names. These are auto-detected if not provided  </dd>
</dl> <h2>OPTIONS <i>'dsctl</i> <i>tls</i> <i>generate-server-cert-csr'</i></h2>
<dl> 
<dt><b>--subject</b> <i>SUBJECT</i>, <b>-s</b> <i>SUBJECT</i></dt> 
<dd>Certificate Subject field to use  </dd> 
<dt><b>--nickname</b> <i>NICKNAME</i></dt> 
<dd>The name of the certificate if different than 'Server-Cert'  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>tls</i> <i>import-client-ca'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] tls import-client-ca [-h] cert_path nickname</p>

<dl> 
<dt><b>cert_path</b></dt> 
<dd>The path to the x509 cert to import as a client trust root  </dd> 
<dt><b>nickname</b></dt> 
<dd>The name of the certificate once imported  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>tls</i> <i>import-ca'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] tls import-ca [-h] <br/> cert_path <br/> nickname [nickname ...]</p>

<dl> 
<dt><b>cert_path</b></dt> 
<dd>The path to the x509 cert to import as a server CA  </dd> 
<dt><b>nickname</b></dt> 
<dd>The name of the certificate once imported  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>tls</i> <i>import-server-cert'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] tls import-server-cert [-h] <br/> [--nickname NICKNAME] <br/> cert_path</p>

<dl> 
<dt><b>cert_path</b></dt> 
<dd>The path to the x509 cert to import as Server-Cert  </dd>
</dl> <h2>OPTIONS <i>'dsctl</i> <i>tls</i> <i>import-server-cert'</i></h2>
<dl> 
<dt><b>--nickname</b> <i>NICKNAME</i></dt> 
<dd>The name of the certificate if different than 'Server-Cert'  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>tls</i> <i>import-server-key-cert'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] tls import-server-key-cert <br/> [-h] [--nickname NICKNAME] cert_path key_path</p>

<dl> 
<dt><b>cert_path</b></dt> 
<dd>The path to the x509 cert to import as Server-Cert  </dd> 
<dt><b>key_path</b></dt> 
<dd>The path to the x509 key to import associated to Server-Cert  </dd>
</dl> <h2>OPTIONS <i>'dsctl</i> <i>tls</i> <i>import-server-key-cert'</i></h2>
<dl> 
<dt><b>--nickname</b> <i>NICKNAME</i></dt> 
<dd>The name of the certificate if different than 'Server-Cert'  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>tls</i> <i>remove-cert'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] tls remove-cert [-h] nickname</p>

<dl> 
<dt><b>nickname</b></dt> 
<dd>The name of the certificate to delete  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>tls</i> <i>export-cert'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] tls export-cert [-h] [--binary-format] <br/> [--output-file OUTPUT_FILE] <br/> nickname</p>

<dl> 
<dt><b>nickname</b></dt> 
<dd>The name of the certificate to export  </dd>
</dl> <h2>OPTIONS <i>'dsctl</i> <i>tls</i> <i>export-cert'</i></h2>
<dl> 
<dt><b>--binary-format</b></dt> 
<dd>Export certificate in DER/binary format  </dd> 
<dt><b>--output-file</b> <i>OUTPUT_FILE</i></dt> 
<dd>The name for the exported certificate. Default name is the certificate nickname with an extension of &quot;.pem&quot; or &quot;.crt&quot;  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>healthcheck'</i></h2>
<p>usage: dsctl [instance] healthcheck [-h] [--list-checks] [--list-errors] <br/> [--dry-run] [--check CHECK [CHECK ...]] <br/> [--exclude-check EXCLUDE_CHECK [EXCLUDE_CHECK ...]]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>healthcheck'</i></h2>
<dl> 
<dt><b>--list-checks</b></dt> 
<dd>List of known checks  </dd> 
<dt><b>--list-errors</b></dt> 
<dd>List of known error codes  </dd> 
<dt><b>--dry-run</b></dt> 
<dd>Do not execute the actual check, only list what would be done  </dd> 
<dt><b>--check</b> <i>CHECK [CHECK ...]</i></dt> 
<dd>Areas to check. These can be obtained by --list-checks. Every element on the left of the colon (:) may be replaced by an asterisk if multiple options on the right are available.  </dd> 
<dt><b>--exclude-check</b> <i>EXCLUDE_CHECK [EXCLUDE_CHECK ...]</i></dt> 
<dd>Areas to skip. These can be obtained by --list-checks. Every element on the left of the colon (:) may be replaced by an asterisk if multiple options on the right are available.  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>get-nsstate'</i></h2>
<p>usage: dsctl [instance] get-nsstate [-h] [--suffix SUFFIX] [--flip FLIP]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>get-nsstate'</i></h2>
<dl> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>The DN of the replication suffix to read the state from  </dd> 
<dt><b>--flip</b> <i>FLIP</i></dt> 
<dd>Flip between Little/Big Endian, this might be required for certain architectures  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>ldifgen'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] ldifgen [-h] <br/> {users,groups,cos-def,cos-template,roles,mod-load,nested} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsctl ldifgen'</i></h2>
<dl> 
<dt><b>dsctl ldifgen</b> <i>users</i></dt> 
<dd>Generate a LDIF containing user entries</dd> 
<dt><b>dsctl ldifgen</b> <i>groups</i></dt> 
<dd>Generate a LDIF containing groups and members</dd> 
<dt><b>dsctl ldifgen</b> <i>cos-def</i></dt> 
<dd>Generate a LDIF containing a COS definition (classic, pointer, or indirect)</dd> 
<dt><b>dsctl ldifgen</b> <i>cos-template</i></dt> 
<dd>Generate a LDIF containing a COS template</dd> 
<dt><b>dsctl ldifgen</b> <i>roles</i></dt> 
<dd>Generate a LDIF containing a role entry (managed, filtered, or indirect)</dd> 
<dt><b>dsctl ldifgen</b> <i>mod-load</i></dt> 
<dd>Generate a LDIF containing modify operations. This is intended to be consumed by ldapmodify.</dd> 
<dt><b>dsctl ldifgen</b> <i>nested</i></dt> 
<dd>Generate a heavily nested database LDIF in a cascading/fractal tree design  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>ldifgen</i> <i>users'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] ldifgen users [-h] [--number NUMBER] <br/> [--suffix SUFFIX] <br/> [--parent PARENT] [--generic] <br/> [--start-idx START_IDX] <br/> [--rdn-cn] [--localize] <br/> [--ldif-file LDIF_FILE]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>ldifgen</i> <i>users'</i></h2>
<dl> 
<dt><b>--number</b> <i>NUMBER</i></dt> 
<dd>The number of users to create.  </dd> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>The database suffix where the entries will be created.  </dd> 
<dt><b>--parent</b> <i>PARENT</i></dt> 
<dd>The parent entry that the user entries should be created under. If not specified, the entries are stored under random Organizational Units.  </dd> 
<dt><b>--generic</b></dt> 
<dd>Create generic entries in the format of &quot;uid=user####&quot;. These entries are also compatible with ldclt.  </dd> 
<dt><b>--start-idx</b> <i>START_IDX</i></dt> 
<dd>For generic LDIF's you can choose the starting index for the user entries. The default is &quot;0&quot;.  </dd> 
<dt><b>--rdn-cn</b></dt> 
<dd>Use the attribute &quot;cn&quot; as the RDN attribute in the DN instead of &quot;uid&quot;  </dd> 
<dt><b>--localize</b></dt> 
<dd>Localize the LDIF data  </dd> 
<dt><b>--ldif-file</b> <i>LDIF_FILE</i></dt> 
<dd>The LDIF file name. Default location is the server's LDIF directory using the name 'ldifgen.ldif'  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>ldifgen</i> <i>groups'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] ldifgen groups [-h] [--number NUMBER] <br/> [--suffix SUFFIX] <br/> [--parent PARENT] <br/> [--num-members NUM_MEMBERS] <br/> [--create-members] <br/> [--member-parent MEMBER_PARENT] <br/> [--member-attr MEMBER_ATTR] <br/> [--ldif-file LDIF_FILE] <br/> NAME</p>

<dl> 
<dt><b>NAME</b></dt> 
<dd>The group name.  </dd>
</dl> <h2>OPTIONS <i>'dsctl</i> <i>ldifgen</i> <i>groups'</i></h2>
<dl> 
<dt><b>--number</b> <i>NUMBER</i></dt> 
<dd>The number of groups to create.  </dd> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>The database suffix where the groups will be created.  </dd> 
<dt><b>--parent</b> <i>PARENT</i></dt> 
<dd>The parent entry that the group entries should be created under. If not specified the groups are stored under the suffix.  </dd> 
<dt><b>--num-members</b> <i>NUM_MEMBERS</i></dt> 
<dd>The number of members in the group. Default is 10000  </dd> 
<dt><b>--create-members</b></dt> 
<dd>Create the member user entries.  </dd> 
<dt><b>--member-parent</b> <i>MEMBER_PARENT</i></dt> 
<dd>The entry DN that the members should be created under. The default is the suffix entry.  </dd> 
<dt><b>--member-attr</b> <i>MEMBER_ATTR</i></dt> 
<dd>The membership attribute to use in the group. Default is &quot;uniquemember&quot;.  </dd> 
<dt><b>--ldif-file</b> <i>LDIF_FILE</i></dt> 
<dd>The LDIF file name. Default location is the server's LDIF directory using the name 'ldifgen.ldif'  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>ldifgen</i> <i>cos-def'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] ldifgen cos-def [-h] [--type TYPE] <br/> [--parent PARENT] <br/> [--create-parent] <br/> [--cos-specifier COS_SPECIFIER] <br/> [--cos-template COS_TEMPLATE] <br/> [--cos-attr [COS_ATTR ...]] <br/> [--ldif-file LDIF_FILE] <br/> NAME</p>

<dl> 
<dt><b>NAME</b></dt> 
<dd>The COS definition name.  </dd>
</dl> <h2>OPTIONS <i>'dsctl</i> <i>ldifgen</i> <i>cos-def'</i></h2>
<dl> 
<dt><b>--type</b> <i>TYPE</i></dt> 
<dd>The COS definition type: &quot;classic&quot;, &quot;pointer&quot;, or &quot;indirect&quot;.  </dd> 
<dt><b>--parent</b> <i>PARENT</i></dt> 
<dd>The parent entry that the COS definition should be created under.  </dd> 
<dt><b>--create-parent</b></dt> 
<dd>Create the parent entry  </dd> 
<dt><b>--cos-specifier</b> <i>COS_SPECIFIER</i></dt> 
<dd>Used in a classic COS definition, this attribute located in the user entry is used to select which COS template to use.  </dd> 
<dt><b>--cos-template</b> <i>COS_TEMPLATE</i></dt> 
<dd>The DN of the COS template entry, only used for &quot;classic&quot; and &quot;pointer&quot; COS definitions.  </dd> 
<dt><b>--cos-attr</b> <i>[COS_ATTR ...]</i></dt> 
<dd>A list of attributes which defines which attribute the COS generates values for.  </dd> 
<dt><b>--ldif-file</b> <i>LDIF_FILE</i></dt> 
<dd>The LDIF file name. Default location is the server's LDIF directory using the name 'ldifgen.ldif'  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>ldifgen</i> <i>cos-template'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] ldifgen cos-template [-h] [--parent PARENT] <br/> [--create-parent] <br/> [--cos-priority COS_PRIORITY] <br/> [--cos-attr-val COS_ATTR_VAL] <br/> [--ldif-file LDIF_FILE] <br/> NAME</p>

<dl> 
<dt><b>NAME</b></dt> 
<dd>The COS template name.  </dd>
</dl> <h2>OPTIONS <i>'dsctl</i> <i>ldifgen</i> <i>cos-template'</i></h2>
<dl> 
<dt><b>--parent</b> <i>PARENT</i></dt> 
<dd>The DN of the entry to store the COS template entry under.  </dd> 
<dt><b>--create-parent</b></dt> 
<dd>Create the parent entry  </dd> 
<dt><b>--cos-priority</b> <i>COS_PRIORITY</i></dt> 
<dd>Sets the priority of this conflicting/competing COS templates.  </dd> 
<dt><b>--cos-attr-val</b> <i>COS_ATTR_VAL</i></dt> 
<dd>defines the attribute and value that the template provides.  </dd> 
<dt><b>--ldif-file</b> <i>LDIF_FILE</i></dt> 
<dd>The LDIF file name. Default location is the server's LDIF directory using the name 'ldifgen.ldif'  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>ldifgen</i> <i>roles'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] ldifgen roles [-h] [--type TYPE] <br/> [--parent PARENT] <br/> [--create-parent] <br/> [--filter FILTER] <br/> [--role-dn [ROLE_DN ...]] <br/> [--ldif-file LDIF_FILE] <br/> NAME</p>

<dl> 
<dt><b>NAME</b></dt> 
<dd>The Role name.  </dd>
</dl> <h2>OPTIONS <i>'dsctl</i> <i>ldifgen</i> <i>roles'</i></h2>
<dl> 
<dt><b>--type</b> <i>TYPE</i></dt> 
<dd>The Role type: &quot;managed&quot;, &quot;filtered&quot;, or &quot;nested&quot;.  </dd> 
<dt><b>--parent</b> <i>PARENT</i></dt> 
<dd>The DN of the entry to store the Role entry under  </dd> 
<dt><b>--create-parent</b></dt> 
<dd>Create the parent entry  </dd> 
<dt><b>--filter</b> <i>FILTER</i></dt> 
<dd>A search filter for gathering Role members. Required for a &quot;filtered&quot; role.  </dd> 
<dt><b>--role-dn</b> <i>[ROLE_DN ...]</i></dt> 
<dd>A DN of a role entry that should be included in this role. Used for &quot;nested&quot; roles only.  </dd> 
<dt><b>--ldif-file</b> <i>LDIF_FILE</i></dt> 
<dd>The LDIF file name. Default location is the server's LDIF directory using the name 'ldifgen.ldif'  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>ldifgen</i> <i>mod-load'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] ldifgen mod-load [-h] [--create-users] <br/> [--delete-users] <br/> [--num-users NUM_USERS] <br/> [--parent PARENT] <br/> [--create-parent] <br/> [--add-users ADD_USERS] <br/> [--del-users DEL_USERS] <br/> [--modrdn-users MODRDN_USERS] <br/> [--mod-users MOD_USERS] <br/> [--mod-attrs [MOD_ATTRS ...]] <br/> [--randomize] <br/> [--ldif-file LDIF_FILE]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>ldifgen</i> <i>mod-load'</i></h2>
<dl> 
<dt><b>--create-users</b></dt> 
<dd>Create the entries that will be modified or deleted. By default the script assumes the user entries already exist.  </dd> 
<dt><b>--delete-users</b></dt> 
<dd>Delete all the user entries at the end of the LDIF.  </dd> 
<dt><b>--num-users</b> <i>NUM_USERS</i></dt> 
<dd>The number of user entries that will be modified or deleted  </dd> 
<dt><b>--parent</b> <i>PARENT</i></dt> 
<dd>The DN of the parent entry where the user entries are located.  </dd> 
<dt><b>--create-parent</b></dt> 
<dd>Create the parent entry  </dd> 
<dt><b>--add-users</b> <i>ADD_USERS</i></dt> 
<dd>The number of additional entries to add during the load.  </dd> 
<dt><b>--del-users</b> <i>DEL_USERS</i></dt> 
<dd>The number of entries to delete during the load.  </dd> 
<dt><b>--modrdn-users</b> <i>MODRDN_USERS</i></dt> 
<dd>The number of entries to perform a modrdn operation on.  </dd> 
<dt><b>--mod-users</b> <i>MOD_USERS</i></dt> 
<dd>The number of entries to modify.  </dd> 
<dt><b>--mod-attrs</b> <i>[MOD_ATTRS ...]</i></dt> 
<dd>List of attributes the script will randomly choose from when modifying an entry. The default is &quot;description&quot;.  </dd> 
<dt><b>--randomize</b></dt> 
<dd>Randomly perform the specified add, mod, delete, and modrdn operations  </dd> 
<dt><b>--ldif-file</b> <i>LDIF_FILE</i></dt> 
<dd>The LDIF file name. Default location is the server's LDIF directory using the name 'ldifgen.ldif'  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>ldifgen</i> <i>nested'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] ldifgen nested [-h] [--num-users NUM_USERS] <br/> [--node-limit NODE_LIMIT] <br/> [--suffix SUFFIX] <br/> [--ldif-file LDIF_FILE]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>ldifgen</i> <i>nested'</i></h2>
<dl> 
<dt><b>--num-users</b> <i>NUM_USERS</i></dt> 
<dd>The total number of user entries to create in the entire LDIF (does not include the container entries).  </dd> 
<dt><b>--node-limit</b> <i>NODE_LIMIT</i></dt> 
<dd>The total number of user entries to create under each node/subtree  </dd> 
<dt><b>--suffix</b> <i>SUFFIX</i></dt> 
<dd>The suffix DN for the LDIF  </dd> 
<dt><b>--ldif-file</b> <i>LDIF_FILE</i></dt> 
<dd>The LDIF file name. Default location is the server's LDIF directory using the name 'ldifgen.ldif'  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>dsrc'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] dsrc [-h] {create,modify,delete,display,repl-mon} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsctl dsrc'</i></h2>
<dl> 
<dt><b>dsctl dsrc</b> <i>create</i></dt> 
<dd>Generate the .dsrc file</dd> 
<dt><b>dsctl dsrc</b> <i>modify</i></dt> 
<dd>Modify the .dsrc file</dd> 
<dt><b>dsctl dsrc</b> <i>delete</i></dt> 
<dd>Delete instance configuration from the .dsrc file.</dd> 
<dt><b>dsctl dsrc</b> <i>display</i></dt> 
<dd>Display the contents of the .dsrc file.</dd> 
<dt><b>dsctl dsrc</b> <i>repl-mon</i></dt> 
<dd>Display the contents of the .dsrc file.  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>dsrc</i> <i>create'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] dsrc create [-h] [--uri URI] <br/> [--basedn BASEDN] <br/> [--people-rdn PEOPLE_RDN] <br/> [--groups-rdn GROUPS_RDN] <br/> [--binddn BINDDN] <br/> [--saslmech SASLMECH] <br/> [--tls-cacertdir TLS_CACERTDIR] <br/> [--tls-cert TLS_CERT] <br/> [--tls-key TLS_KEY] <br/> [--tls-reqcert TLS_REQCERT] <br/> [--starttls] [--pwdfile PWDFILE] <br/> [--do-it]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>dsrc</i> <i>create'</i></h2>
<dl> 
<dt><b>--uri</b> <i>URI</i></dt> 
<dd>The URI (LDAP URL) for the Directory Server instance.  </dd> 
<dt><b>--basedn</b> <i>BASEDN</i></dt> 
<dd>The default database suffix.  </dd> 
<dt><b>--people-rdn</b> <i>PEOPLE_RDN</i></dt> 
<dd>Set the RDN for the 'people' subtree. Default is &quot;ou=people&quot;  </dd> 
<dt><b>--groups-rdn</b> <i>GROUPS_RDN</i></dt> 
<dd>Set the RDN for the 'groups' subtree. Default is &quot;ou=groups&quot;  </dd> 
<dt><b>--binddn</b> <i>BINDDN</i></dt> 
<dd>The default Bind DN used or authentication.  </dd> 
<dt><b>--saslmech</b> <i>SASLMECH</i></dt> 
<dd>The SASL mechanism to use: PLAIN or EXTERNAL.  </dd> 
<dt><b>--tls-cacertdir</b> <i>TLS_CACERTDIR</i></dt> 
<dd>The directory containing the Trusted Certificate Authority certificate.  </dd> 
<dt><b>--tls-cert</b> <i>TLS_CERT</i></dt> 
<dd>The absolute file name to the server certificate.  </dd> 
<dt><b>--tls-key</b> <i>TLS_KEY</i></dt> 
<dd>The absolute file name to the server certificate key.  </dd> 
<dt><b>--tls-reqcert</b> <i>TLS_REQCERT</i></dt> 
<dd>Request certificate strength: 'never', 'allow', 'hard'  </dd> 
<dt><b>--starttls</b></dt> 
<dd>Use startTLS for connection to the server.  </dd> 
<dt><b>--pwdfile</b> <i>PWDFILE</i></dt> 
<dd>The absolute path to a file containing the Bind DN's password.  </dd> 
<dt><b>--do-it</b></dt> 
<dd>Create the file without any confirmation.  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>dsrc</i> <i>modify'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] dsrc modify [-h] [--uri [URI]] <br/> [--basedn [BASEDN]] <br/> [--people-rdn [PEOPLE_RDN]] <br/> [--groups-rdn [GROUPS_RDN]] <br/> [--binddn [BINDDN]] <br/> [--saslmech [SASLMECH]] <br/> [--tls-cacertdir [TLS_CACERTDIR]] <br/> [--tls-cert [TLS_CERT]] <br/> [--tls-key [TLS_KEY]] <br/> [--tls-reqcert [TLS_REQCERT]] <br/> [--starttls] [--cancel-starttls] <br/> [--pwdfile [PWDFILE]] [--do-it]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>dsrc</i> <i>modify'</i></h2>
<dl> 
<dt><b>--uri</b> <i>[URI]</i></dt> 
<dd>The URI (LDAP URL) for the Directory Server instance.  </dd> 
<dt><b>--basedn</b> <i>[BASEDN]</i></dt> 
<dd>The default database suffix.  </dd> 
<dt><b>--people-rdn</b> <i>[PEOPLE_RDN]</i></dt> 
<dd>Sets the RDN used for the 'people' container  </dd> 
<dt><b>--groups-rdn</b> <i>[GROUPS_RDN]</i></dt> 
<dd>Sets the RDN used for the 'groups' container  </dd> 
<dt><b>--binddn</b> <i>[BINDDN]</i></dt> 
<dd>The default Bind DN used or authentication.  </dd> 
<dt><b>--saslmech</b> <i>[SASLMECH]</i></dt> 
<dd>The SASL mechanism to use: PLAIN or EXTERNAL.  </dd> 
<dt><b>--tls-cacertdir</b> <i>[TLS_CACERTDIR]</i></dt> 
<dd>The directory containing the Trusted Certificate Authority certificate.  </dd> 
<dt><b>--tls-cert</b> <i>[TLS_CERT]</i></dt> 
<dd>The absolute file name to the server certificate.  </dd> 
<dt><b>--tls-key</b> <i>[TLS_KEY]</i></dt> 
<dd>The absolute file name to the server certificate key.  </dd> 
<dt><b>--tls-reqcert</b> <i>[TLS_REQCERT]</i></dt> 
<dd>Request certificate strength: 'never', 'allow', 'hard'  </dd> 
<dt><b>--starttls</b></dt> 
<dd>Use startTLS for connection to the server.  </dd> 
<dt><b>--cancel-starttls</b></dt> 
<dd>Do not use startTLS for connection to the server.  </dd> 
<dt><b>--pwdfile</b> <i>[PWDFILE]</i></dt> 
<dd>The absolute path to a file containing the Bind DN's password.  </dd> 
<dt><b>--do-it</b></dt> 
<dd>Update the file without any confirmation.  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>dsrc</i> <i>delete'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] dsrc delete [-h] [--do-it]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>dsrc</i> <i>delete'</i></h2>
<dl> 
<dt><b>--do-it</b></dt> 
<dd>Delete this instance's configuration from the .dsrc file.  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>dsrc</i> <i>display'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] dsrc display [-h]</p>
 <h2>COMMAND <i>'dsctl</i> <i>dsrc</i> <i>repl-mon'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] dsrc repl-mon [-h] <br/> [--add-conn ADD_CONN [ADD_CONN ...]] <br/> [--del-conn DEL_CONN [DEL_CONN ...]] <br/> [--add-alias ADD_ALIAS [ADD_ALIAS ...]] <br/> [--del-alias DEL_ALIAS [DEL_ALIAS ...]]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>dsrc</i> <i>repl-mon'</i></h2>
<dl> 
<dt><b>--add-conn</b> <i>ADD_CONN [ADD_CONN ...]</i></dt> 
<dd>Add a replica connection: 'NAME:HOST:PORT:BINDDN:CREDENTIAL'  </dd> 
<dt><b>--del-conn</b> <i>DEL_CONN [DEL_CONN ...]</i></dt> 
<dd>delete a replica connection by its NAME  </dd> 
<dt><b>--add-alias</b> <i>ADD_ALIAS [ADD_ALIAS ...]</i></dt> 
<dd>Add a host/port alias: 'ALIAS_NAME:HOST:PORT'  </dd> 
<dt><b>--del-alias</b> <i>DEL_ALIAS [DEL_ALIAS ...]</i></dt> 
<dd>delete a host/port alias by its ALIAS_NAME  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>cockpit'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] cockpit [-h] <br/> {enable,open-firewall,disable,close-firewall} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsctl cockpit'</i></h2>
<dl> 
<dt><b>dsctl cockpit</b> <i>enable</i></dt> 
<dd>Enable the Cockpit socket</dd> 
<dt><b>dsctl cockpit</b> <i>open-firewall</i></dt> 
<dd>Open the firewall for the &quot;cockpit&quot; service</dd> 
<dt><b>dsctl cockpit</b> <i>disable</i></dt> 
<dd>Disable the Cockpit socket</dd> 
<dt><b>dsctl cockpit</b> <i>close-firewall</i></dt> 
<dd>Remove the &quot;cockpit&quot; service from the firewall settings  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>cockpit</i> <i>enable'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] cockpit enable [-h]</p>
 <h2>COMMAND <i>'dsctl</i> <i>cockpit</i> <i>open-firewall'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] cockpit open-firewall [-h] [--zone ZONE]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>cockpit</i> <i>open-firewall'</i></h2>
<dl> 
<dt><b>--zone</b> <i>ZONE</i></dt> 
<dd>The firewall zone  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>cockpit</i> <i>disable'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] cockpit disable [-h]</p>
 <h2>COMMAND <i>'dsctl</i> <i>cockpit</i> <i>close-firewall'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] cockpit close-firewall [-h]</p>
 <h2>COMMAND <i>'dsctl</i> <i>dblib'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] dblib [-h] {bdb2mdb,mdb2bdb,cleanup} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsctl dblib'</i></h2>
<dl> 
<dt><b>dsctl dblib</b> <i>bdb2mdb</i></dt> 
<dd>Migrate bdb databases to lmdb</dd> 
<dt><b>dsctl dblib</b> <i>mdb2bdb</i></dt> 
<dd>Migrate lmdb databases to bdb</dd> 
<dt><b>dsctl dblib</b> <i>cleanup</i></dt> 
<dd>Remove migration ldif file and old database  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>dblib</i> <i>bdb2mdb'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] dblib bdb2mdb [-h] [--tmpdir TMPDIR]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>dblib</i> <i>bdb2mdb'</i></h2>
<dl> 
<dt><b>--tmpdir</b> <i>TMPDIR</i></dt> 
<dd>ldif migration files directory path.  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>dblib</i> <i>mdb2bdb'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] dblib mdb2bdb [-h] [--tmpdir TMPDIR]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>dblib</i> <i>mdb2bdb'</i></h2>
<dl> 
<dt><b>--tmpdir</b> <i>TMPDIR</i></dt> 
<dd>ldif migration files directory path.  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>dblib</i> <i>cleanup'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] dblib cleanup [-h]</p>
 <h2>COMMAND <i>'dsctl</i> <i>thread-pool'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] thread-pool [-h] {status} ...</p>
 <h2>POSITIONAL ARGUMENTS <i>'dsctl thread-pool'</i></h2>
<dl> 
<dt><b>dsctl thread-pool</b> <i>status</i></dt> 
<dd>Display pool gauges and per-worker activity without an LDAP connection  </dd>
</dl> <h2>COMMAND <i>'dsctl</i> <i>thread-pool</i> <i>status'</i></h2>
<p>usage: dsctl [-v] [-j] [instance] thread-pool status [-h] [--file FILE]</p>
 <h2>OPTIONS <i>'dsctl</i> <i>thread-pool</i> <i>status'</i></h2>
<dl> 
<dt><b>--file</b> <i>FILE</i></dt> 
<dd>Read this thread-pool status file instead of the instance's live file (e.g. a crash file preserved as threadpool.YYYYMMDD-HHMMSS)  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display verbose operation tracing during command execution  </dd> 
<dt><b>-j</b>, <b>--json</b></dt> 
<dd>Return result in JSON object  </dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List available Directory Server instances  </dd>
</dl> <h2>AUTHOR</h2>
<pre>&quot;Red Hat, Inc., and William Brown&quot; &lt;389-devel@lists.fedoraproject.org&gt;</pre>
