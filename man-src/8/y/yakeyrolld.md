---
title: "yakeyrolld(8)"
name: "yakeyrolld"
section: "8"
letter: "y"
url: "/docs/linux/man/8-yakeyrolld/"
description: "YAKEYROLLD – utility for generating a sequence of KSK and ZSK for a zone."
---

<p>YAKEYROLLD – utility for generating a sequence of KSK and ZSK for a zone.</p> <h2>SYNOPSIS</h2>
<pre><code>yakeyrolld command [argument]</code></pre><h2>DESCRIPTION</h2>
<p>The yakeyrolld program generates a sequence of <i>KSK</i> and <i>ZSK</i> for a zone, with all the steps of their lifecycles.</p>
<p>yakeyrolld is part of the YADIFA distribution from EURid vzw/asbl. The latest version of YADIFA can be found on: <br/> <br/> <b>http://www.yadifa.eu/download</b> <br/> <br/>
</p>
 <h2>LIFECYCLE</h2>
<p>A lifecyle for a key has several steps:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>Time of creation</dd> 
<dt><b>*</b></dt> 
<dd>Time of publication</dd> 
<dt><b>*</b></dt> 
<dd>Time of activation</dd> 
<dt><b>*</b></dt> 
<dd>Time of de-activation</dd> 
<dt><b>*</b></dt> 
<dd>Time of un-publication.</dd>
</dl>
<p>These times are determined using a cron-like schedule. <br/>
</p>
<p>For all these steps, it computes the following:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>The expected <i>DNSSEC</i> and <i>RRSIG</i> <i>DNSSEC</i> records on the primary before the step is started</dd> 
<dt><b>*</b></dt> 
<dd>The <i>ZSK</i> files to add</dd> 
<dt><b>*</b></dt> 
<dd>The <i>ZSK</i> files to remove</dd> 
<dt><b>*</b></dt> 
<dd>The <i>DNSSEC</i> and <i>RRSIG</i> <i>DNSKEY</i> records to add</dd> 
<dt><b>*</b></dt> 
<dd>The <i>DNSKEY</i> and <i>RRSIG</i> <i>DNSKEY</i> records to remove</dd> 
<dt><b>*</b></dt> 
<dd>The expected <i>DNSKEY</i> and <i>RRSIG</i> <i>DNSKEY</i> records on the dns primary after the step has been completed.</dd>
</dl>
<p>Each step is stored as a file. The file contains fields like:</p>
<dl> 
<dt><b>epochus </b> An integer with the epoch of the step expressed in microseconds.</dt> 
 
<dt><b>dateus </b> A user-friendly date text matching the epochus field.</dt> 
 
<dt><b>actions </b> A list of actions expected to happen on the step (informational).</dt> 
 
<dt><b>debug </b> A text meant to help understand the step (informational).</dt> 
 
<dt><b>update </b> Each entry is a dynamic update command to be sent to the server.</dt> 
 
<dt><b>expect </b> Each entry defines one record expected to be in the zone on the server prior to executing the current step.</dt> 
 
<dt><b>endresult </b> Each entry defines one record expected to be in the zone on the server after the step has been executed.</dt> 
 
<dt><b>add </b> Defines a key file to create in <i>keys-path</i>.</dt> 
 
<dt><b>del </b> Names a key file to delete from <i>keys-path</i>.</dt> 

</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>--help|-h </b> Shows the help</dt> 
 
<dt><b>--version|-V </b> Prints the version of the software</dt> 
 
<dt><b>--config|-c </b> <i>configfile</i> Sets the configuration file to use</dt> 
 
<dt><b>--mode|-m </b> <i>generate | play | playloop | print | print-json </i> Sets the program mode</dt> 
 
<dt><b>--domain </b> <i>fqdn</i> The domain name</dt> 
 
<dt><b>--path|-p </b> <i>directory</i> The directory where to store the keys</dt> 
 
<dt><b>--server|-s </b> <i>address</i> The address of the server</dt> 
 
<dt><b>--ttl|-t </b> <i>seconds</i> The <i>ttl</i> to use for both <i>dnskey</i> and <i>rrsig</i> records</dt> 
 
<dt><b>--explain </b> prints the planned schedule</dt> 
 
<dt><b>--reset </b> start by removing all the keys and create a new KSK and a new ZSK. The server will not be queried.</dt> 
 
<dt><b>--policy </b> Name of the policy to use</dt> 
 
<dt><b>--from </b> <i>time</i> The lower time bound covered by the plan (now)</dt> 
 
<dt><b>--until </b> <i>time</i> The upper time bound covered by the plan (+1y)</dt> 
 
<dt><b>--dryrun </b> Do not write files to disk, do not send updates to the server</dt> 
 
<dt><b>--wait </b> Wait for yadifad to answer before starting to work (default)</dt> 
 
<dt><b>--nowait </b> Do not wait for yadifad to answer before starting to work</dt> 
 
<dt><b>--daemon </b> Daemonise the program for supported modes (default)</dt> 
 
<dt><b>--nodaemon </b> Do not daemonise the program</dt> 
 
<dt><b>--noconfirm </b> Do not ask for confirmation before doing a data reset</dt> 

</dl> <h2>USAGE</h2>
<p>The yakeyrolld daemon writes key files in the yadifad keys directory and pushes DNSKEY and RRSIG records with a dynamic update. <br/> Zones managed by the keyroll needs to have the rrsig-nsupdate-allowed setting enabled (&lt;zone&gt; section). <br/> In generation mode, the daemon needs access to both the plan and private keys directory. <br/> For all other modes, the private keys directory is ignored. <br/> When not doing any kind of generation, they should not be kept on the machine. Their encrypted backup sitting in a safe place. <br/>
</p>
<dl> 
<dt><b>Initialisation</b></dt> 
<dd>Destroys all current data that could exist and starts from nothing. Creates all the steps of the rolls for the next two years. Creates all the private keys in a separate directory. <br/> The directory that contains the private key files is required for this command as private keys will be added. <p>yakeyrolld <b>-m </b><i>generate</i> <b>--until </b><i>+1y</i> <i>--reset</i></p> </dd> 
<dt><b>Renewal</b></dt> 
<dd>In order to extend a plan further, simply do another generation. <br/> The operation loads the current plan, extends it to cover the new limit date and saves the updated modified version back on disk. <br/> Previously stored private keys may be used to generate signatures and new private keys may be added. <br/> Because of this, the directory that contains the private key files is required for this command. <p>yakeyrolld <b>-m </b><i>generate</i> <b>--until </b><i>+1y</i></p> </dd> 
<dt><b>Plan calendar</b></dt> 
<dd>Details of the current plan can be printed on stdout using: <p>yakeyrolld <b>-m </b><i>print</i></p> <p>The output format of that command isn't meant to be parsed by a program.</p> <p>For a script, use instead:</p> <p>yakeyrolld <b>-m </b><i>print-json</i></p> </dd> 
<dt><b>Daemon</b></dt> 
<dd>To start the rolling the keys and pushing them to the server, use: <p>yakeyrolld <b>-m </b><i>playloop</i></p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>${SYSCONFDIR}/yakeyrolld.conf</dt> 
<dd>The default yakeyrolld configuration file.</dd> 
<dt>yakeyrolld.conf.5</dt> 
<dd>Configuration man page for yakeyrolld.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>yakeyrolld.conf</i>(5)</p> <h2>REQUIREMENTS</h2>
<dl> 
<dt>OpenSSL</dt> 
<dd>yakeyrolld requires OpenSSL version 1.1.1 or later.</dd>
</dl> <h2>CHANGES</h2>
<p>Please check the ChangeLog file from the sources code.</p> <h2>VERSION</h2>
<p>Version: 3.0.9 of 2026-03-24.</p> <h2>MAILINGLIST</h2>
<p>There is a mailinglist for questions relating to any program in the yadifa package: <br/>
</p>
<dl> 
<dt><b>*</b></dt> 
<dd><b>yadifa-users@mailinglists.yadifa.eu</b> <br/> for submitting questions/answers.</dd> 
<dt><b>*</b></dt> 
<dd><b>http://www.yadifa.eu/mailing-list-users</b> <br/> for subscription requests.</dd>
</dl>
<p>If you would like to stay informed about new versions and official patches send a subscription request to via:</p>
<dl> 
<dt><b>*</b></dt> 
<dd><b>http://www.yadifa.eu/mailing-list-announcements</b></dd>
</dl>
<p>(this is a read-only list).</p> <h2>LICENSE AND COPYRIGHT</h2>
<dl> 
<dt>Copyright</dt> 
<dd>(C)2011-2025, EURid <br/> B-1831 Diegem, Belgium <br/> <b>info@yadifa.eu</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Gery Van Emelen <br/> Email: <b>Gery.VanEmelen@EURid.eu</b> <br/> Eric Diaz Fernandez <br/> Email: <b>Eric.DiazFernandez@EURid.eu</b></p>
<p>WWW: <b>http://www.EURid.eu</b></p>
