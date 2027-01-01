---
title: "globus-gram-audit(8)"
name: "globus-gram-audit"
section: "8"
letter: "g"
url: "/docs/linux/man/8-globus-gram-audit/"
description: "globus-gram-audit – Load GRAM5 audit records into a database"
---

<p>globus-gram-audit – Load GRAM5 audit records into a database</p> <h2>SYNOPSIS</h2>
<pre><code>globus-gram-audit [ --conf CONFIG-FILE ] [ --create | --update=OLD-VERSION ] [ --check ] [ --delete ] [ --audit-directory=AUDITDIR ] [ --quiet ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>globus-gram-audit</b> program loads audit records to an SQL-based database. It reads /etc/globus-job-manager.conf by default to determine the audit directory and then uploads all files in that directory that contain valid audit records to the database configured by the <b>globus_gram_job_manager_auditing_setup_scripts</b> package. If the upload completes successfully, the audit files will be removed.</p>
<p>The full set of command-line options to <b>globus-gram-audit</b> consist of:</p>
<p><b>--conf </b><b></b><i>CONFIG-FILE</i></p>
<p>Use <i>CONFIG-FILE</i> instead of the default from the configuration file for audit database configuration.</p>
<p><b>--check</b></p>
<p>Check whether the insertion of a record was successful by querying the database after inserting the records. This is used in tests.</p>
<p><b>--delete</b></p>
<p>Delete audit records from the database right after inserting them. This is used in tests to avoid filling the database with test records.</p>
<p><b>--audit-directory </b><b></b><i>AUDITDIR</i></p>
<p>Look for audit records in <i>AUDITDIR</i>, instead of looking in the directory specified in the job manager configuration. This is used in tests to control which records are loaded to the database and then deleted.</p>
<p><b>--query </b><b></b><i>SQL</i></p>
<p>Perform the given SQL query on the audit database. This uses the database information from the configuration file to determine how to contact the database.</p>
<p><b>--quiet</b></p>
<p>Reduce the amount of output for common operations.</p> <h2>FILES</h2>
<p>The <b>globus-gram-audit</b> uses the following files:</p>
<p><b>/etc/globus-gram-job-manager.conf</b></p>
<p>GRAM5 job manager configuration. It includes the default path to the audit directory</p>
<p><b>/etc/globus-gram-audit.conf</b></p>
<p>Audit configuration. It includes the information needed to contact the audit database.</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
