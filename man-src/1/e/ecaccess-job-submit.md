---
title: "ecaccess-job-submit(1)"
name: "ecaccess-job-submit"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-job-submit/"
description: "ecaccess-job-submit – Submit a new ECaccess Job"
---

<p>ecaccess-job-submit – Submit a new ECaccess Job</p> <h2>SYNOPSIS</h2>
<p>ecaccess-job-submit -version|-help|-manual</p><p>ecaccess-job-submit [-debug] [-distant] [-bufsize length] [-scheduledDate date] [-noDirectives] [-gateway name] [-remote location] [-transferOutput] [-transferError] [-transferInput] [-keep] [-eventIds list] [-sterr2Stdout] [-noRenew] [-mailTo email] [-onStart] [-onSuccess] [-onFailure] [-onRetry] [-jobName name] [-manPage content] [-lifeTime days] [-retryCount number] [-retryFrequency frequency] [-queueName name] source</p><h2>DESCRIPTION</h2>
<p>Allow submitting the <i>source</i> script on either the default ECaccess batch queue or the ECaccess batch queue specified with the <i>-queueName</i> option. ECaccess batch queue name can be obtained with the <b>ecaccess-queue-list</b> command (the default queue is the first in the list).</p>
<p>A special service (see option <b>-eventIds</b>) allows to automatically submit jobs to be run when certain points in the daily ECMWF operational forecast suite have been reached. The main purpose is to ensure that certain data is available before e.g. submitting a MARS request. These events correspond to the different stages when the ECMWF operational activity has produced certain data or products. The list of events can be retrieved with the <b>ecaccess-event-list</b> command.</p>
<p>In order to facilitate the migration from the old ECtools (ecjreq/ecjput commands) the equivalents options can be set using their old names (e.g. <b>-at</b> for <b>-scheduledDate</b>). This should limit the scripts modifications for job submissions.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>source</i></dt> 
<dd>The name of the file which contains the job input script (depending of the -distant option this file is either at ECMWF or local to your workstation).</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-distant</b></dt> 
<dd>By default the <i>source</i> is specifying a file which is local to your workstation. Using this option allow submitting a script which is already at ECMWF.</dd> 
<dt><b>-bufsize</b> <i>length</i></dt> 
<dd>Specify the <i>length</i> of the buffer (in bytes) which is used to upload the file. The larger the buffer the smaller the number of http/s requests. By default a buffer of 524288 bytes (512KB) is used. This option only apply for local scripts (no <b>-distant</b>).</dd> 
<dt><b>-at, -scheduledDate</b> <i>date</i></dt> 
<dd>Allow specifying the start <i>date</i> for the Job. By default the job will start as soon as possible. The format for the date is 'yyyy-MM-dd HH:mm'.</dd> 
<dt><b>-nd, -noDirectives</b></dt> 
<dd>Allow submitting a job with no scheduler directives. Some default directives will be added to your input script to allow processing the job.</dd> 
<dt><b>-tg, -gateway</b> <i>name</i></dt> 
<dd>This is the <i>name</i> of the target ECaccess Gateway for the transfers. It is by default the Gateway you are connected to. In order to get the name of your current Gateway you can use the <b>ecaccess-gateway-name</b> command. When using the commands at ECMWF the default Gateway is always &quot;boaccess.ecmwf.int&quot;.</dd> 
<dt><b>-tr, -remote</b> <i>location</i></dt> 
<dd>Defines the target ECtrans <i>location</i> in the format <i>association-name</i><b>[</b><i>@protocol</i><i></i><b>]</b>.</dd> 
<dt><b>-to, -transferOutput</b></dt> 
<dd>Request the transfer of the job standard output to the gateway and remote location defined in the <b>-gateway</b> and <b>-remote</b> options.</dd> 
<dt><b>-te, -transferError</b></dt> 
<dd>Request the transfer of the job error output to the gateway and remote location defined in the <b>-gateway</b> and <b>-remote</b> options.</dd> 
<dt><b>-ti, -transferInput</b></dt> 
<dd>Request the transfer of the job input to the gateway and remote location defined in the <b>-gateway</b> and <b>-remote</b> options.</dd> 
<dt><b>-tk, -keep</b></dt> 
<dd>Allow keeping the transfers requests in the spool.</dd> 
<dt><b>-ni, -eventIds</b> <i>list</i></dt> 
<dd>Allow giving a <i>list</i> of event-identifiers to subscribe to with the Job. The list should be separated by ';' or ','. Only one job will be launched when all the events in the list have been reached. To submit the same job to multiple events, one will need to submit the job to each event separately.</dd> 
<dt><b>-eo, -sterr2Stdout</b></dt> 
<dd>Force redirection of the job standard error output (stderr) to the job standard output (stdout).</dd> 
<dt><b>-ro, -noRenew</b></dt> 
<dd>The job subscriptions to events will not be renewed.</dd> 
<dt><b>-mu, -mailTo</b> <i>email</i></dt> 
<dd>Defines the target <i>email</i> address (default: current ECMWF user identifier).</dd> 
<dt><b>-mb, -onStart</b></dt> 
<dd>Allow sending a mail when the execution/transfer begins.</dd> 
<dt><b>-me, -onSuccess</b></dt> 
<dd>Allow sending a mail when the execution/transfer ends.</dd> 
<dt><b>-mf, -onFailure</b></dt> 
<dd>Allow sending a mail when the execution/transfer fails.</dd> 
<dt><b>-mr, -onRetry</b></dt> 
<dd>Allow sending a mail when the execution/transfer retries.</dd> 
<dt><b>-queueName</b> <i>name</i></dt> 
<dd>The name of the ECaccess batch queue to submit the job to.</dd> 
<dt><b>-jn, -jobName</b> <i>name</i></dt> 
<dd>Allow specifying a <i>name</i> for the new Job (other than the Job Identifier). If no name is specified then the name of the input script is used.</dd> 
<dt><b>-mp, -manPage</b> <i>content</i></dt> 
<dd>Allow giving the man page <i>content</i> which will be displayed to the ECMWF operators in case of problems with your Job (e.g. what to do or who to contact).</dd> 
<dt><b>-lt, -lifeTime</b> <i>days</i></dt> 
<dd>Allow specifying the job input/output life time in <i>days</i>. The default is 7 days.</dd> 
<dt><b>-rc, -retryCount</b> <i>number</i></dt> 
<dd>Defines the <i>number</i> of retries. The default is 0.</dd> 
<dt><b>-rf, -retryFrequency</b> <i>frequency</i></dt> 
<dd>Defines the <i>frequency</i> of retries in seconds. The default is 600 seconds.</dd> 
<dt><b>-version</b></dt> 
<dd>Display version number and exits.</dd> 
<dt><b>-help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>-manual</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>-retry</b> <i>count</i></dt> 
<dd>Number of SSL connection retries per 5s to ECMWF. This parameter only apply to the initial SSL connection initiated by the command to the ECMWF server. It does not apply to all the subsequent requests made afteward as it is mainly targeting errors that can happen from time to time during the SSL handshake. Default is no retry.</dd> 
<dt><b>-debug</b></dt> 
<dd>Display the SOAP and SSL messages exchanged.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>ecaccess-job-submit -noDirectives</b> <i>./test.txt</i></p>
<p>Transfer the local file <i>test.txt</i> to your ECMWF spool and submit the job to the default ECaccess batch queue. The source does not have any directives.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-queue-list</b>, <b>ecaccess-event-list</b>, <b>ecaccess-job-delete</b>, <b>ecaccess-job-get</b>, <b>ecaccess-job-list</b> <b>ecaccess-job-restart</b> and <b>ecaccess</b>.</p>
