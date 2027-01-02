---
title: "pam_abl(1)"
name: "pam_abl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pam_abl/"
description: "pam_abl – query or purge the databases used by the pam_abl module."
---

<p>pam_abl – query or purge the databases used by the pam_abl module.</p> <h2>SYNOPSIS</h2>
<pre><code>pam_abl [OPTION] [CONFIG]</code></pre><h2>DESCRIPTION</h2>
<p>Provides a non-pam interface to the infomration stored in the pam_abl module databases. CONFIG is the name of the pam_abl config file (default: /etc/security/pam_abl.conf). The config file is read to discover the names of the pam_abl databases, the rules that control purging of old data from them and commands to run when a user or host switches state.</p> <h2>OPTIONS</h2> <h3>MAINTENANCE</h3>
<p><b>-h, --help</b></p>
<p>See this message.</p>
<p><b>-d, --debugcommand</b></p>
<p>Print the block/clear commands split in arguments.</p>
<p><b>-p, --purge</b></p>
<p>Purge databases according to purge rules in config.</p>
<p><b>-r, --relative</b></p>
<p>Display times relative to now.</p>
<p><b>-v, --verbose</b></p>
<p>Verbose output.</p> <h3>NON-PAM INTERACTION</h3>
<p><b>-f, --fail</b></p>
<p>Fail user or host.</p>
<p><b>-w, --whitelist</b></p>
<p>Perform whitelisting (remove from blacklist, does not provide immunity).</p>
<p><b>-c, --check</b></p>
<p>Check status. Returns non-zero if currently blocked Prints <i>name: status</i> if verboseness is specified. If more than one host or user is given, checks only the first host/user pair.</p>
<p><b>-u, --update</b></p>
<p>Update the state of all users/hosts in the db. This will also cause the appropriate scripts to be called.</p>
<p><b>-s, --service</b></p>
<p>Operate in context of specified service. Defaults to <i>none</i>.</p>
<p><b>-U, --user</b></p>
<p>Operate on user (wildcards are ok for whitelisting).</p>
<p><b>-H, --host</b></p>
<p>Operate on host (wildcards are ok for whitelisting).</p>
<p><b>-R, --reason</b></p>
<p>Only used when -f is provided (defaults to &quot;AUTH&quot;). Specifies why the authentication failed. Possible values are USER, HOST, BOTH, AUTH</p>
<p>If you specified commands to run in your configuration, those commands will try to run if the host or user switches state (blocked &lt;→ clear) since the last time it was checked. The command will only be able to run, however, if you supply enough information to fill in the substitutions in the command. For instance, if your host_clr_command uses the %s parameter, you will need to specify the service with -s in order for the command to actually run.</p> <h2>EXAMPLES</h2>
<p>Obtain a list of failed hosts and users:</p>
<p>$ pam_abl</p>
<p>Obtain a full list of failures listing times relative to now:</p>
<p>$ pam_abl -rv $ pam_abl --relative --verbose</p>
<p>Purge old data:</p>
<p>$ pam_abl -p $ pam_abl --purge</p>
<p>Unblock all example.com, somewhere.com hosts:</p>
<p>$ pam_abl -w -H *.example.com -H \*.somewhere.com</p>
<p>Fail the host badguy.com and the user joe because the authentication failed:</p>
<p>$ pam_abl -f -H badguy.com -U joe -R AUTH</p>
<p>Check whether joe is currently allowed to use your neato service from somehost, running the necessary commands if he switches state:</p>
<p>$ pam_abl -c -U joe -H somehost -s neato</p>
<p>Because the user/host state is only updated when an attempt is made, you can manually force pam-abl to update the states and call the correct scripts:</p>
<p>$ pam_abl -u</p> <h2>AUTHORS</h2>
<p>Lode Mertens &lt;pam-abl@danta.be&gt;</p>
<p>Andy Armstrong &lt;andy@hexten.net&gt;</p>
<p>Chris Tasma &lt;pam-abl@deksai.com&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;pam-abl@deksai.com&gt; or using the bugtracker on sourceforge.</p> <h2>SEE ALSO</h2>
<p>pam_abl.conf(5), pam_abl(8)</p> <h2>AUTHOR</h2>
<p><b>Chris Tasma</b></p>
<p>Author.</p>
