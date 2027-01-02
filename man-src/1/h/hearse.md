---
title: "hearse(1)"
name: "hearse"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hearse/"
description: "hearse – exchange Nethack bones files with other players"
---

<p>hearse – exchange Nethack bones files with other players</p> <h2>SYNOPSIS</h2>
<pre><code>hearse [-b | --bones-dir dir] [--bones-mode mode] [-c | --config-file file] [--cron] [--debug] [--delete-uploaded] [--help] [--lock-file file] [-q | --quiet] [--run-as-me] [--run-as-user user] [--run-as-group group] [--server-url url] [--stamp-file file] [--user-email address] [--user-token token] [--user-token-file file] [--version]</code></pre><h2>DESCRIPTION</h2>
<p>Nethack sometimes saves the level on which you die (including your stuff, what killed you, and your ghost) in a &quot;bones file&quot;. These files get loaded into later Nethack games. If you're the only Nethack player on your system you'll only get bones files you created yourself.</p>
<p><b>hearse</b> lets you automatically exchange Nethack bones file with other players. When run it uploads any new bones files it finds on your system, then downloads any bones files the server feels like giving it. See &lt;http://www.argon.org/~roderick/hearse/&gt; for more information.</p>
<p>An important thing to note is that by default using <b>hearse</b> will cause you to end up with more bones than you otherwise would have. This changes the game's balance and is considered by many players to be a mild form of cheating. You can address this by turning on the <b>--delete-uploaded</b> option, but the down side is you'll never encounter your own bones files.</p>
<p>In order to use the Hearse server, you've got to supply your email address. Do this by using the <b>--user-email</b> switch the first time you use the program, or by putting &quot;user-email <i>address</i>&quot; in the config file. Your email address will only be used to contact you about Hearse, and will never be given to any third party. If you enter an invalid address, the server won't be able to support you if you download a bad bones file, and will be forced to ban you if any of your uploaded files are bad.</p>
<p>Hearse was set up as a service to the Nethack community. Please respect that; abuse of the service can only lead to it being removed.</p> <h2>QUICK START</h2>
<p>The defaults are set up for a Linux system using a nethack binary which is either set-uid or set-gid games. If this is what you've got, as root run</p>

<pre>    # hearse --user-email your@address.com
</pre>
<p>one time by hand, then put</p>

<pre>    0 3 * * * root perl -we 'sleep rand 3600'; hearse --quiet
</pre>
<p>in <i>/etc/crontab</i>.</p> <h2>CONFIGURATION</h2>
<p><b>hearse</b> comes with default values for its various configuration settings which match the way many Linux systems are set up. If any of them don't match your system, you can either change them in a configuration file, or you can specify the right values via command line switches. This last isn't as onerous as it sounds, because most people run it from cron. You can put the switches in the crontab file and leave it at that. If you'd rather use a configuration file, you can use the default location (<i>/etc/nethack/hearse.conf</i>), or use the <b>-c</b> (aka <b>--config-file</b>) switch to specify the file you'd like to use.</p>
<p>The configuration file can specify all of the options for which it makes sense, using the long version of the option name followed by the value. Blank and commented lines are ignored in the usual fashion. A string value can be given as &quot;-&quot; to mean the empty string. Booleans can use on/off/true/false/yes/no/1/0. A sample <i>hearse.conf</i> is included with the distribution. Eg,</p>

<pre>    bones-dir           /local/games/nethackdir
    bones-mode          600
    quiet               on
    run-as-user         daemon
    run-as-group        -
    user-token-file     /local/games/nethackdir/hearse.user-token
</pre> <h2>PRIVILEGES</h2>
<p><b>hearse</b> needs to run with permissions like those used by Nethack itself, so that it can read and write the bones files. It should not be made set-uid or set-gid, though; it hasn't been audited for that.</p>
<p>The default configuration will try to set both the user and group ids to &quot;games&quot;. Nethack itself will generally only be set-id to either one or the other, but using both hurts nothing and allows <b>hearse</b> to run as-is on more systems. This will only work if you run <b>hearse</b> as root.</p>
<p>If you want to disable <b>hearse</b>'s id setting and take care of it externally you can use the <b>--run-as-me</b> switch to turn it off, or the <b>--run-as-user</b> and <b>--run-as-group</b> switches for finer grained control. Specify '' or &quot;-&quot; for either of the latter to disable just that thing.</p> <h2>RUNNING FROM CRON</h2>
<p>If you're using the pre-packaged <i>.deb</i> or <i>.rpm</i> version of <b>hearse</b>, the program is already set up to run automatically (both daily and when you connect to the Internet). You don't have to do anything unless you want to change this behavior. If you're installing <b>hearse</b> by hand, read on.</p>
<p>The normal way to use the program is to run it from cron, either daily or on whatever schedule you like. (There's no harm in running it often, if it doesn't find any new bones files it doesn't even contact the server.) If letting it manage its own permissions, you'd just run it as root. Eg, to run it some time in the 3:00 hour, put something like</p>

<pre>    0 3 * * * root perl -we 'sleep rand 3600'; hearse --quiet
</pre>
<p>in <i>/etc/crontab</i>. The randomization is to prevent the server from getting hammered at the top of each time zone's 3:00 hour.</p>
<p>If you'd like to see what the server's doing, you can use <b>--cron</b> rather than <b>--quiet</b>. This will cause it to output its status message, but only when it actually transfers a bones file.</p> <h2>RUNNING FOR MULTIPLE NETHACK VARIANTS</h2>
<p>If you use multiple Nethack variants which are supported by the Hearse server, you can run <b>hearse</b> for all of them. The normal way to do this is to run <b>hearse</b> once for each variant, specifying the bones directory on the command line</p>

<pre>    # hearse -b /var/games/slashem
</pre>
<p>leaving the rest of the configuration settings to be read from the configuration file. The last upload time is by default stored in the bones directory, so everything just works.</p>
<p>The Hearse protocol requires that you have only a single concurrent connection for each user account (it decides what kind of bones file to send you based on the kind you most recently uploaded), so <b>hearse</b> does locking on the user token file in order to ensure this. See the <b>--lock-file</b> switch for more info.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--bones-dir</b> <i>dir</i></dt> 
<dd>Specify the bones directory. By default the program uses the first of <i>/var/games/nethack</i>, <i>/usr/games/lib/nethackdir</i>, and the current directory which contains a file called <i>record</i>.</dd> 
<dt><b>--bones-mode</b> <i>mode</i></dt> 
<dd>Specify the mode for the bones files <b>hearse</b> creates. The default is 660.</dd> 
<dt><b>-c</b>, <b>--config-file</b> <i>file</i></dt> 
<dd>Specify an alternative configuration file. The default is <i>/etc/nethack/hearse.conf</i>.</dd> 
<dt><b>--cron</b></dt> 
<dd>Suppress the &quot;no bones to upload&quot; message. This makes it so that there's no output at all when there's nothing to do, but you still see what's going on when bones files are transfered. This is a nice way to run it from cron if you want to keep an eye on it.</dd> 
<dt><b>--debug</b></dt> 
<dd>Turn debugging on.</dd> 
<dt><b>--delete-uploaded</b></dt> 
<dd>Delete locally generated bones files after uploading them. Some people might want to do this in order to avoid changing the game's balance. Since the server normally gives you 1 bones file for each one you upload, if you delete your local bones after uploading them you'll end up with the same number of bones you otherwise would have had, but they'll be somebody else's rather than your own.</dd> 
<dt><b>--help</b></dt> 
<dd>Show the usage message and die.</dd> 
<dt><b>--lock-file</b> <i>file</i></dt> 
<dd>The Hearse protocol requires that <b>hearse</b> do locking to be sure that only a single connection per user can happen at a time. It does this by locking the <b>--user-token-file</b>. You should not generally change this, but if you have special requirements (that that file be read only, eg), you can override it with this switch. Use '' to disable locking (which I do not recommend).</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't output information messages.</dd> 
<dt><b>--run-as-me</b></dt> 
<dd>Turn off both <b>--run-as-user</b> and <b>--run-as-group</b>.</dd> 
<dt><b>--run-as-user</b> <i>user</i></dt> 
<dd>Use <i>user</i> as the real and effecitve user id, default &quot;games&quot;. You've generally got to be root for this to work.</dd> 
<dt><b>--run-as-group</b> <i>group</i></dt> 
<dd>Use <i>group</i> as the real and effecitve group id, default &quot;games&quot;. You've generally got to be root for this to work.</dd> 
<dt><b>--server-url</b> <i>url</i></dt> 
<dd>Specify the URL for the server program. See the source or the <b>--help</b> message for the default.</dd> 
<dt><b>--stamp-file</b> <i>file</i></dt> 
<dd><b>hearse</b> only tries to upload bones files which were created since the last time it sucessfully talked to the server. The modification time of the <b>--stamp-file</b> (<i>.hearse.timestamp</i> by default) tells it when that was. This path is taken relative to the <b>--bones-dir</b> (unless it's absolute).</dd> 
<dt><b>--user-email</b> <i>address</i></dt> 
<dd>Specify your email address. You only have to do this the first time you run <b>hearse</b>.</dd> 
<dt><b>--user-token</b> <i>token</i></dt> 
<dd>Specify your user token directly. You won't normally need to do this, as <b>hearse</b> requests the token from the server and stores it in the <b>--user-token-file</b> for later retrieval.</dd> 
<dt><b>--user-token-file</b> <i>file</i></dt> 
<dd>Specify the file used to store the user token, by default <i>/etc/nethack/hearse.user-token</i>.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version number and exit.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>The code is licensed under the GNU GPL. Check &lt;http://www.argon.org/~roderick/hearse/&gt; for updated versions.</p> <h2>AUTHOR</h2>
<p>This Unix client was written by Roderick Schertler &lt;roderick@argon.org&gt;. The Hearse protocol, server, and Windows client were written by Alexis Manning &lt;alexismanning@hotpop.com&gt;.</p>
