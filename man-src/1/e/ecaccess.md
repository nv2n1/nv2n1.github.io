---
title: "ecaccess(1)"
name: "ecaccess"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess/"
description: "ECaccess Tools (ECTools) – The ECaccess Tools gives Member States (in the following \"Member States\" (MS) includes \"Co-operating States\") and other ECMWF users batch access to the ECMWF computing and archiving..."
---

<p>ECaccess Tools (ECTools) – The ECaccess Tools gives Member States (in the following &quot;Member States&quot; (MS) includes &quot;Co-operating States&quot;) and other ECMWF users batch access to the ECMWF computing and archiving facilities for the management of files, file transfers and jobs. Access is available via the Internet as well as via RMDCN.</p> <h2>AUTHENTICATION</h2> <h3>ECaccess Certificate</h3>
<p>Using the ECaccess Tools requires a valid ECaccess Certificate.</p>
<p>The ECaccess Certificate is a standard X509 digital Certificate saved on the user's computer as a file. It identifies a user to the ECaccess Gateway. The ECaccess Certification Authority (ECCA) signs each Certificate. Therefore, when a user provides his Certificate to the gateway, its signature is checked using the ECCA public key for verification.</p>
<p>The ECaccess certificate is by default valid for 7 days for all services.</p>
<p>The ECaccess Tools are also available at ECMWF. As you have already been validated to enter ECMWF, you will not need a Certificate when using these ECaccess shell commands localy.</p> <h3>Creating a Certificate</h3>
<p>The ECaccess Certificate must be stored in the &quot;$HOME/.eccert.crt&quot; file and can be created with one of the following method (both methods requires an ECMWF user identifier and token PASSCODE):</p>
<p><i>Using the &quot;ecaccess-certificate-create&quot; command:</i></p>
<p>Please refer to the man page of the command for more details.</p>
<p><i>Using the Web interface:</i></p>
<p>Login to the Web server and in the menu click the &quot;Get Certificate&quot; option to download the new ECaccess Certificate.</p> <h2>ECACCESS FILE SYSTEM</h2>
<p>When accessing FILEs at ECMWF through the ECtools, the following domains are available:</p>

<pre>   HOME: the $HOME directory (home:)
   SCRATCH: the $SCRATCH directory (scratch:)
   ECFS: the ECFS directory (ec:)
   ECTMP: the ECTMP directory (ectmp:)
   HOST: any server at ECMWF ({host-name}:)
</pre> <h3>Path</h3>
<p>The format of the path is the following: &quot;[domain:][/user-id/]path&quot;</p>
<p>If no user-id is specified then the current user-id is selected by default. The user-id parameter is not valid with the HOST domain.</p>
<p>If no domain is specified then an absolute path will translate to an absolute path on the ecgate server and a relative path will translate to a path in the HOME directory of the current user.</p> <h3>Exemples</h3>
<pre>   &quot;bin/a.out&quot;                           a.out file in the $HOME/bin directory of the current user
   &quot;home:bin/a.out&quot;                      a.out file in the $HOME/bin directory of the current user
   &quot;/tmp/a.out&quot;                          a.out file in the /tmp directory on ecgate
   &quot;home:/xyz/bin/a.out&quot;                 a.out file in the $HOME/bin directory of user xyz
   &quot;ec:bin/a.out&quot;                        a.out file in the ECFS bin directory of the current user
   &quot;ec:/xyz/bin/a.out&quot;                   a.out file in the ECFS bin directory of user xyz
   &quot;c1a:/c1a/tmp/systems/xyz/a.out&quot;      a.out file in the /c1a/tmp/systems/xyz/ directory of c1a
</pre> <h3>Commands</h3>
<p>In the DESCRIPTION section you will find the FILEs commands which can be used to manage the files at ECMWF. Whenever a parameter or an option refer to an ECaccess File then the &quot;[domain:][/user-id/]path&quot; syntax apply.</p> <h2>ECTRANS</h2>
<p>ECtrans refers to unattended file transfers initiated from ECMWF.</p>
<p>ECtrans allows transfering files between ECMWF and remote sites. Like the UNIX &quot;rcp&quot; command, ECtrans requires no password to be specified on the command line for the remote host: the ECaccess gateway performs the security checking. Unlike standard FTP, ECtrans is suitable for unattended file transfers in scripts, cron jobs, etc., as it avoids the problems inherent in storing passwords in text files and sending passwords across networks.</p>
<p>Even if you don't have a local gateway installed, you can benefit from ECtrans by using the ECMWF ECaccess gateway. Please note that in this case the transfer is not as secured as when a Member State ECaccess gateway is used.</p> <h3>Target location</h3>
<p>Users who wish to transfer files between ECMWF and Member State servers need to declare one or more remote Member State users (msuser association) for the storage/retrieval of the remote file. This can be done through the ECaccess Web interface of the target gateway. For every &quot;msuser&quot; declaration, the hostname and the login username and password need to be specified.</p>
<p>After the ECaccess gateway installation, the Member State ECaccess system administrator can customise the access methods for file transfers. These will be displayed through the ECaccess Web interface. Several schemes can be implemented, such as:</p>
<p><b>1</b> - The target directory for a particular destination is a sub-directory of a central directory configured by the administrator, with the sub-directory name matching the msuser name. <b>2</b> - The target directory for all file transfers to a given destination is a sub-directory of the msusers home directory. The administrator configures the sub-directory name. <b>3</b> - The target directory for a given destination is configurable by the user. The administrator determines whether or not the user is allowed to include &quot;..&quot; in the directory path.</p>
<p>Target directories can be located on:</p>
<p><b>1</b> - Member State servers running a standard FTP service accessible from the ECaccess gateway. This is known as a &quot;genericFtp&quot; destination and is the most convenient way of getting the files to the system you want, under the specified user ID. <b>2</b> - The server running the ECaccess gateway. This is known as a &quot;genericFile&quot; destination. All users will share in a common directory the files transferred using this destination. <b>3</b> - Member State servers running a proprietary application. The administrator provides ectrans with the implementation of the access protocol. The administrator can also use more complex rules to define special target locations for ECMWF users, Member State users or groups of Member State users. The command &quot;ectinfo&quot; described in the next section can be used to get the translated URL of a target location, giving a Member State user identifier and a destination name (passwords are displayed as ***).</p> <h3>Commands</h3>
<p>In the DESCRIPTION section you will find the ECtrans Association and Transfer Management commands which can be used to manage the ECtrans Associations and associated Transfers.</p> <h2>EVENTS</h2>
<p>ECMWF maintains some notifications (events) which are linked to ECMWF's operational activity and offers the service for time-critical jobs. This service is also available to MS users who maintain their own notifications and can therefore create simple dependencies between different activities, at ECMWF and remote sites.</p> <h3>Commands</h3>
<p>In the DESCRIPTION section you will find the Events Management commands which can be used to manage such Events.</p> <h2>DESCRIPTION</h2>
<p>The ECaccess Tools are organized under nine categories covering access to the whole computing and archiving facilities of ECMWF. Each command is documented with its own man page which provide explanation as well as examples on how to use it.</p>
<p>The following options are common to all the ECtools:</p>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>-manual</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>-retry</b> <i>count</i></dt> 
<dd>Number of SSL connection retries per 5s to ECMWF. This parameter only apply to the initial SSL connection initiated by the command to the ECMWF server. It does not apply to all the subsequent requests made afteward as it is mainly targeting errors that can happen from time to time during the SSL handshake. Default is no retry.</dd> 
<dt><b>-debug</b></dt> 
<dd>Display the SOAP and SSL messages exchanged.</dd>
</dl> <h3>Shell commands for certificate management (ecaccess-certificate-*)</h3>
<pre>   ecaccess-certificate-create  - Create Certificate for the ECtools
   ecaccess-certificate-list    - List Available Operations
</pre> <h3>Shell commands for file management (ecaccess-file-*)</h3>
<pre>   ecaccess-file-chmod          - Change ECaccess File Mode Bits
   ecaccess-file-copy           - Copy an ECaccess File
   ecaccess-file-delete         - Remove an ECaccess File
   ecaccess-file-dir            - List ECaccess Directory Contents
   ecaccess-file-get            - Download an ECaccess File
   ecaccess-file-mdelete        - Delete Multiple ECaccess Files at once
   ecaccess-file-mget           - Download Multiple ECaccess Files at once
   ecaccess-file-mkdir          - Make a Directory on the ECaccess File System
   ecaccess-file-modtime        - Show the Last Modification Time of an ECaccess File
   ecaccess-file-move           - Move or Rename ECaccess Files
   ecaccess-file-mput           - Upload Multiple Local Files on the ECaccess File System at once
   ecaccess-file-put            - Upload a File on the ECaccess File System
   ecaccess-file-rmdir          - Remove a Directory on the ECaccess File System
   ecaccess-file-size           - Show the Size of an ECaccess File
</pre> <h3>Shell commands for batch job management (ecaccess-job/queue-*)</h3>
<pre>   ecaccess-job-delete          - Delete an ECaccess Job
   ecaccess-job-get             - Download a Job Output/Input/Error File
   ecaccess-job-list            - List all ECaccess Jobs
   ecaccess-job-restart         - Restart an ECaccess Job
   ecaccess-job-submit          - Submit a new ECaccess Job
   ecaccess-queue-list          - List available queues
</pre> <h3>Shell commands for management of events at ECMWF (ecaccess-event-*)</h3>
<pre>   ecaccess-event-list          - List available events
   ecaccess-event-send          - Trigger an ECaccess Event
</pre> <h3>Shell commands for management of ECtrans Associations (ecaccess-association-*)</h3>
<pre>   ecaccess-association-delete  - Delete Association
   ecaccess-association-get     - Get the Association Descriptive File
   ecaccess-association-list    - List your ECtrans associations
   ecaccess-association-protocol- List the supported ECtrans Protocol
   ecaccess-association-put     - Update/Create an Association
</pre> <h3>Shell commands for management of ECtrans Transfers (ecaccess-ectrans-*)</h3>
<pre>   ecaccess-ectrans-delete      - Delete ECtrans
   ecaccess-ectrans-list        - List all ectrans transfers
   ecaccess-ectrans-request     - Request a new ECtrans transfer
   ecaccess-ectrans-restart     - Restart an existing ECtrans transfer
</pre> <h3>Shell commands for getting ECaccess Gateways information (ecaccess-gateway-*)</h3>
<pre>   ecaccess-gateway-list        - List the ECaccess Gateways
   ecaccess-gateway-name        - Display the name of the default ECaccess Gateway
   ecaccess-gateway-connected   - Display the ECaccess Gateway Connection Status
</pre> <h3>Shell commands for general information at ECMWF</h3>
<pre>   ecaccess-cosinfo             - Display ConsInfo from ECMWF
</pre> <h2>SEE ALSO</h2>
<p><b>ecaccess-association-delete</b>, <b>ecaccess-association-get</b>, <b>ecaccess-association-list</b>, <b>ecaccess-association-protocol</b>, <b>ecaccess-association-put</b>, <b>ecaccess-certificate-create</b>, <b>ecaccess-certificate-list</b>, <b>ecaccess-cosinfo</b>, <b>ecaccess-ectrans-delete</b>, <b>ecaccess-ectrans-list</b>, <b>ecaccess-ectrans-request</b>, <b>ecaccess-ectrans-restart</b>, <b>ecaccess-event-list</b>, <b>ecaccess-event-send</b>, <b>ecaccess-file-chmod</b>, <b>ecaccess-file-copy</b>, <b>ecaccess-file-delete</b>, <b>ecaccess-file-dir</b>, <b>ecaccess-file-get</b>, <b>ecaccess-file-mdelete</b>, <b>ecaccess-file-mget</b>, <b>ecaccess-file-mkdir</b>, <b>ecaccess-file-modtime</b>, <b>ecaccess-file-move</b>, <b>ecaccess-file-mput</b>, <b>ecaccess-file-put</b>, <b>ecaccess-file-rmdir</b>, <b>ecaccess-file-size</b>, <b>ecaccess-gateway-list</b>, <b>ecaccess-gateway-name</b>, <b>ecaccess-job-delete</b>, <b>ecaccess-job-get</b>, <b>ecaccess-job-list</b>, <b>ecaccess-job-restart</b>, <b>ecaccess-job-submit</b> and <b>ecaccess-queue-list</b>.</p>
