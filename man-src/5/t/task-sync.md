---
title: "task-sync(5)"
name: "task-sync"
section: "5"
letter: "t"
url: "/docs/linux/man/5-task-sync/"
description: "task-sync – A discussion and tutorial for the various task(1) data synchronization capabilities."
---

<p>task-sync – A discussion and tutorial for the various <b><a href="/docs/linux/man/1-task/">task</a></b>(1) data synchronization capabilities.</p>
 <h2>INTRODUCTION</h2>
<p>Taskwarrior can synchronize your tasks to a server. This has a few benefits: <br/> - Makes your tasks accessible from multiple systems, called &quot;replicas&quot;. <br/> - Provides a backup of your tasks. <br/> - Saves disk space.</p>
<p>For example, you might want a replica of your tasks on your laptop and on your phone.</p>
<p>NOTE: A side-effect of synchronization is that once changes have been synchronized, they cannot be undone. This means that each time synchronization is run, it is no longer possible to undo previous operations.</p>
 <h2>MANAGING SYNCHRONIZATION</h2> <h3>Adding a Replica</h3>
<p>To add a new replica, configure a new, empty replica identically to the existing replica, and run `task sync`.</p>
 <h3>When to Synchronize</h3>
<p>For synchronization to a server, a common solution is to run</p>

<pre>    $ task sync</pre>
<p>periodically, such as via <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8)<b>.</b></p>
 <h2>CONFIGURATION</h2>
<p>Taskwarrior provides several options for synchronizing your tasks:</p>
<p> <br/> - To a server specifically designed to handle Taskwarrior data. <br/> + To a cloud storage provider. Currently both AWS and GCP are supported. <br/> - To a local, on-disk file.</p>
<p>For most of these, you will need an encryption secret used to encrypt and decrypt your tasks. This can be any secret string, and must match for all replicas sharing tasks.</p>

<pre>    $ task config sync.encryption_secret &lt;encryption_secret&gt;</pre>
<p>Tools such as <b><a href="/docs/linux/man/1-pwgen/">pwgen</a></b>(1) can generate suitable secret values.</p>
 <h3>Sync Server</h3>
<p>To synchronize your tasks to a sync server, you will need the following information from the server administrator:</p>
<p> <br/> - The server's URL (such as &quot;https://tw.example.com/path&quot;) <br/> - A client ID (&quot;client_id&quot;) identifying your tasks</p>
<p>Configure Taskwarrior with these details:</p>

<pre>    $ task config sync.server.url               &lt;url&gt;
    $ task config sync.server.client_id         &lt;client_id&gt;</pre>
<p>Note that the URL must include the scheme, such as 'http://' or 'https://'.</p>
<p> <br/> $ task config sync.server.origin &lt;origin&gt;</p>
<p>Is a deprecated synonym for &quot;sync.server.url&quot;.</p>
 <h3>Google Cloud Platform</h3>
<p>To synchronize your tasks to GCP, use the GCP Console to create a new project, and within that project a new Cloud Storage bucket. The default settings for the bucket are adequate.</p>
<p>Authenticate to the project with:</p>

<pre>    $ gcloud config set project $PROJECT_NAME
    $ gcloud auth application-default login</pre>
<p>Then configure Taskwarrior with:</p>

<pre>    $ task config sync.gcp.bucket               &lt;bucket-name&gt;</pre>
<p>However you can bring your own service account credentials if your `application-default` is already being used by some other application</p>
<p>To begin, navigate to the &quot;IAM and Admin&quot; section in the Navigation Menu, then select &quot;Roles.&quot;</p>
<p>On the top menu bar within the &quot;Roles&quot; section, click &quot;CREATE ROLE.&quot; Provide an appropriate name and description for the new role.</p>
<p>Add permissions to your new role using the filter &quot;Service:storage&quot; (not the &quot;Filter permissions by role&quot; input box). Select the following permissions:</p>
<p> <br/> - storage.buckets.create <br/> - storage.buckets.get <br/> - storage.buckets.update <br/> - storage.objects.create <br/> - storage.objects.delete <br/> - storage.objects.get <br/> - storage.objects.list <br/> - storage.objects.update</p>
<p>Create your new role.</p>
<p>On the left sidebar, navigate to &quot;Service accounts.&quot;</p>
<p>On the top menu bar within the &quot;Service accounts&quot; section, click &quot;CREATE SERVICE ACCOUNT.&quot; Provide an appropriate name and description for the new service account. Select the role you just created and complete the service account creation process.</p>
<p>Now, in the Service Account dashboard, click into the new service account and select &quot;keys&quot; on the top menu bar. Click on &quot;ADD KEY&quot; to create and download a new key (a JSON key).</p>
<p>Then configure Taskwarrior with:</p>

<pre>    $ task config sync.gcp.bucket               &lt;bucket-name&gt;
    $ task config sync.gcp.credential_path      &lt;absolute-path-to-downloaded-credentials&gt;</pre>
 <h3>Amazon Web Services</h3>
<p>To synchronize your tasks to AWS, select a region near you and use the AWS console to create a new S3 bucket. The default settings for the bucket are adequate. In particular, ensure that no lifecycle policies are enabled, as they may automatically delete or transition objects, potentially impacting data availability.</p>
<p>You will also need an AWS IAM user with the following policy, where BUCKETNAME is the name of the bucket. The same user can be configured for multiple Taskwarrior clients.</p>

<pre>    {
        &quot;Version&quot;: &quot;2012-10-17&quot;,
        &quot;Statement&quot;: [
            {
                &quot;Sid&quot;: &quot;TaskChampion&quot;,
                &quot;Effect&quot;: &quot;Allow&quot;,
                &quot;Action&quot;: [
                    &quot;s3:PutObject&quot;,
                    &quot;s3:GetObject&quot;,
                    &quot;s3:ListBucket&quot;,
                    &quot;s3:DeleteObject&quot;
                ],
                &quot;Resource&quot;: [
                    &quot;arn:aws:s3:::BUCKETNAME&quot;,
                    &quot;arn:aws:s3:::BUCKETNAME/*&quot;
                ]
            }
        ]
    }</pre>
<p>To create such a user, create a new policy in the IAM console, select the JSON option in the policy editor, and paste the policy. Click &quot;Next&quot; and give the policy a name such as &quot;TaskwarriorSync&quot;. Next, create a new user, with a name of your choosing, select &quot;Attach Policies Directly&quot;, and then choose the newly-created policy.</p>
<p>You will need access keys configured for the new user. Find the user in the user list, open the &quot;Security Credentials&quot; tab, then click &quot;Create access key&quot; and follow the steps.</p>
<p>At this point, you can choose how to provide those credentials to Taskwarrior. The simplest is to include them in the Taskwarrior configuration:</p>

<pre>    $ task config sync.aws.region              &lt;region&gt;
    $ task config sync.aws.bucket              &lt;bucket-name&gt;
    $ task config sync.aws.access_key_id       &lt;access-key-id&gt;
    $ task config sync.aws.secret_access_key   &lt;secret-access-key&gt;</pre>
<p>Alternatively, you can set up an AWS CLI profile, using a profile name of your choosing such as &quot;taskwarrior-creds&quot;:</p>

<pre>    $ aws configure --profile taskwarrior-creds</pre>
<p>Enter the access key ID and secret access key. The default region and format are not important. Then configure Taskwarrior with:</p>

<pre>    $ task config sync.aws.region              &lt;region&gt;
    $ task config sync.aws.bucket              &lt;bucket-name&gt;
    $ task config sync.aws.profile             taskwarrior-creds</pre>
<p>To use AWS's default credential sources, such as environment variables, the default profile, or an instance profile, set</p>

<pre>    $ task config sync.aws.region              &lt;region&gt;
    $ task config sync.aws.bucket              &lt;bucket-name&gt;
    $ task config sync.aws.default_credentials true</pre>
 <h3>Local Synchronization</h3>
<p>In order to take advantage of synchronization's side effect of saving disk space without setting up a remote server, it is possible to sync tasks locally. To configure local sync:</p>

<pre>    $ task config sync.local.server_dir /path/to/sync</pre>
<p>The default configuration is to sync to a database in the task directory (&quot;data.location&quot;).</p>
 <h2>RUNNING TASKCHAMPION-SYNC-SERVER</h2>
<p>The TaskChampion sync server is an HTTP server supporting multiple users. Users are identified by a client ID, and users with different client IDs are entirely independent. Task data is encrypted by Taskwarrior, and the sync server never sees un-encrypted data.</p>
<p>The server is developed in https://github.com/GothenburgBitFactory/taskchampion-sync-server.</p>
 <h3>Adding a New User</h3>
<p>To add a new user to the server, invent a new client ID with a tool like `uuidgen` or an online UUID generator. There is no need to configure the server for this new client ID: the sync server will automatically create a new user whenever presented with a new client ID. Supply the ID, along with the URL, to the user for inclusion in their Taskwarrior config. The user should invent their own &quot;encryption_secret&quot;.</p>
 <h2>AVOIDING DUPLICATE RECURRING TASKS</h2>
<p>If you run multiple clients that sync to the same server, you will need to run this command on your primary client (the one you use most often):</p>

<pre>    $ task config recurrence on</pre>
<p>And on the other clients, run:</p>

<pre>    $ task config recurrence off</pre>
<p>This protects you against the effects of a sync/duplication bug.</p>
 <h2>ALTERNATIVE: FILE SHARING SERVICES</h2>
<p>There are many file sharing services, such as DropBox, Amazon S3, Google Drive, SkyDrive and more. This technique involves storing your .task directory in a shared directory under the control of the file hosting services.</p>
<p>Syncing happens quickly, although it is possible to run into conflict situations when there is no network connectivity, and the tasks are modified in two separate locations. This is because the file hosting service knows only about files, and it has no idea how to merge tasks. Avoid this problem by never modifying the same task on two machines, without an intervening sync.</p>
<p>Setup simply involves creating the directory and modifying your data.location configuration variable like this:</p>

<pre>    $ task config data.location /path/to/shared/directory</pre>
<p>Strengths: <br/> - Good client support <br/> - Easy setup <br/> - Transparent use</p>
<p>Weaknesses: <br/> - Tasks are not properly merged</p>

 <h2>CREDITS &amp; COPYRIGHTS</h2>
<p>Copyright (C) 2006 - 2021 T. Babej, P. Beckingham, F. Hernandez.</p>
<p>Taskwarrior is distributed under the MIT license. See https://www.opensource.org/licenses/mit-license.php for more information.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-task/">task</a>(1),</b> <b><a href="/docs/linux/man/5-taskrc/">taskrc</a>(5),</b> <b><a href="/docs/linux/man/5-task-color/">task-color</a>(5),</b></p>
<p>For more information regarding Taskwarrior, see the following:</p>

<dl> 
<dt>The official site at</dt> 
<dd>&lt;https://taskwarrior.org&gt;  </dd> 
<dt>The official code repository at</dt> 
<dd>&lt;https://github.com/GothenburgBitFactory/taskwarrior&gt;  </dd> 
<dt>You can contact the project by emailing</dt> 
<dd>&lt;support@GothenburgBitFactory.org&gt;  </dd>
</dl> <h2>REPORTING BUGS</h2>
<dl> 
<dt>Bugs in Taskwarrior may be reported to the issue-tracker at</dt> 
<dd>&lt;https://github.com/GothenburgBitFactory/taskwarrior/issues&gt;</dd>
</dl>
