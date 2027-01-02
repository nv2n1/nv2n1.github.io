---
title: "jabber-querybot(1)"
name: "jabber-querybot"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jabber-querybot/"
description: "jabber-querybot – a modular perl jabber bot"
---

<p>jabber-querybot – a modular perl jabber bot</p> <h2>DESCRIPTION</h2>
<p>jabber-querybot connects a jabber account and wait for messages. If a message comes in, it forward it to your self programmed modul. The return string of your module, jabber-querybot send it back to the jabber sender.</p>
<p>It is designed to be re-usable and to make it easy to write small Jabber bots that do one thing and do it well. A simple concept with a lot of examples and experiences are implemented.</p>
<p>1. Create a jabber account on a jabber-server around</p>
<p>2. Create a bot application:</p>

<pre> cd examples
 cp Querymodule.pm /etc/jabber-querybot/Mybot.pm
 cd /etc/jabber-querybot
 ln -s Mybot.pm Querymodule.pm
</pre>
<p>Modify login parameters to your jabber-bot-account</p>
<p>vim Mybot.pm</p>

<pre>  our $hostname        = &quot;swissjabber.ch&quot;;
  our $user            = &quot;&quot;;
  our $password        = &quot;&quot;;
  our $ident           = &quot;Testbot&quot;;
  our $bot_admin       = &quot;\@swissjabber.ch&quot;;
  our $port            = &quot;5222&quot;;
  our $timeout         = &quot;5&quot;;
  our $service_name    = &quot;$user\@$hostname&quot;;
  our $bot_description = &quot;Bot help title
  Bot description&quot;;
</pre>
<p>For each jabber message, jabber-querybot will execute sub run_query, that you can write here your application.</p>
<p>You can control how your jabber response will be:</p>
<ul> <li>error = error message stanza</li> <li>presence = error as presence stanza</li> <li>ignore = ignore message</li>
</ul> <h2>OPTIONS</h2>
<p>jabber-querybot has a lot of variables which you can easy modify for what you need:</p> <h3>querystatus</h3>
<p>$querystatus = [ 0 | 1 ]</p>
<ul> <li>0 = Bot will not proceed any incoming jabber messages.</li> <li>1 = Bot will proceed incoming messages.</li>
</ul> <h3>penalty_status</h3>
<p>If the bot has too much workload, it goes to penalty status and wait some time until his status change back to normal.</p>
<p>$timer_reconnect_default = 21600</p>
<p>Every 21600 seconds (6 hours) the bot will shutdown automatically, wait 10 seconds and starting up again.</p>
<p>$timer_auto_query = 0</p>
<p>If you set in your module this variable to 60, the bot will every 60 seconds call the function <b>run_auto_query()</b> which you may use for several things.</p> <h3>System load</h3>
<p>If your systems load is &gt;=6, this bot will shutdown the jabber connection and check every 10 seconds systems load. If load &lt;=2, bot will start over.</p> <h2>EXAMPLES</h2>
<p>/usr/share/doc/jabber-querybot/examples/Testbot.pm</p> <h2>FILES</h2>
<p>/etc/jabber-querybot/Querymodule.pm</p>
<p>/usr/bin/jabber-querybot</p> <h2>RESOURCES</h2>
<p>http://github.com/micressor/jabber-querybot/</p> <h2>METHODS</h2> <h3><b>InMessage()</b></h3>
<p>An incoming jabber message to the bot will hook this function.</p>
<dl> 
<dt>•</dt> 
<dd>Read parameters of incoming stanza</dd>
</dl> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>Decode utf8 string</dd>
</dl> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>increment timer overload and do not process message if bot is overloaded.</dd>
</dl> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>Ignore message if it is from myself</dd>
</dl> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>Be sure, that it is not a message from another transport</dd>
</dl> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>Check any systemcommands for the bot</dd>
</dl> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>If the bot has sleeping status, change it to work</dd>
</dl> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>We process only normal text or chat type jabber messages</dd>
</dl> <h3></h3>
<ul> <li>And now we give the real text string which was incoming to the bot via <b>run_query()</b>.</li> <li>If <b>run_query()</b> say us 'ignore` we do a log entry and do not answer via jabber to the user.</li>
</ul> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>If <b>run_query()</b> says 'error` we send a jabber error stanza with the status message from <b>run_query()</b> back to the user.</dd>
</dl> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>If there was no error, we update the statistic vars and send the answer from <b>run_query()</b> back to the jabber user.</dd>
</dl> <h3><b>connect_server()</b></h3>
<p>This function connects to the jabber server with the given credentials from Querymodule.pm.</p> <h3></h3>
<p>Set the call back functions. This functions will be executed if a message of the types &lt;message/&gt; &lt;iq/&gt; or &lt;presence/&gt; are incoming.</p> <h3><b>Stop()</b></h3>
<p>Shutdown jabber connection and exit main program</p> <h3><b>disconnect_server()</b></h3>
<p>Only disconnect from the jabber-server.</p> <h3><b>reconnect_server()</b></h3>
<p>Reconnect and create a log entry.</p> <h3><b>InIQ()</b></h3>
<p>We do not proceed any iq (information query), this is only for statisic.</p> <h3><b>InPresence()</b></h3>
<ul> <li>Increment timer overload</li> <li>Do not process message if we are overloaded <b>penalty_handler()</b>.</li>
</ul> <h3></h3>
<p>We have a problem in Net::Jabber. An incoming message with a ` in resource blocks the bot. We will hotfix that for the moment.</p> <h3></h3>
<p>A subscription type `subscribe` is incoming. Send `subscribed` tho the user and say hello ;)</p> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>Send presence to user</dd>
</dl> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>Remove subscription if a user remove this bot from his roster</dd>
</dl> <h3><b>sendPresence()</b></h3>
<p>Send presence information to user</p> <h3><b>systemcommands()</b></h3>
<dl> 
<dt>•</dt> 
<dd>If user type '!help` send a help instruction to the user</dd>
</dl> <h3></h3>
<dl> 
<dt>•</dt> 
<dd>Send statistic information to the user if he types '!status`</dd>
</dl> <h3></h3>
<ul> <li>Is it a bot command?</li> <li>Is the bot command from the bot admin? If not, send &quot;not allowed&quot;</li> <li>'!shutdown` will shutdown your bot via jabber invoke.</li> <li>'!query off` turn off queries</li> <li>'!query on` turn on queries</li>
</ul> <h3><b>get_barejid()</b></h3>
<p>Remove resource id from a jabber id.</p> <h3><b>calcualte_stats()</b></h3>
<p>Calculate message statistics</p> <h3><b>jabber_set_presence()</b></h3>
<p>Set new presence if we have another presence status or we have set the force flag (for transport presence).</p> <h3><b>jabber_send_message()</b></h3>
<p>This function send all jabber messages which are outgoing from the jabber-querybot.</p> <h3><b>set_wakeup_mode()</b></h3>
<p>Set jabber presence via <b>jabber_set_presence()</b></p> <h3><b>penalty_handler()</b></h3>
<p>This function checks if the bot is overloaded with incoming messages and reject if it is. Two times that's ok so 2:1 because while in main.</p> <h3></h3>
<p>Bot admin got every time an answer.</p> <h3><b>jabber_add_footer()</b></h3>
<p>Add footer to the processed message.</p> <h3><b>calcualte_elapsed_time()</b></h3>
<p>Calculate elapsed worktime for a query</p> <h3><b>sendError()</b></h3>
<p>sendError($message, $from, $to, 404, &quot;text&quot;);</p> <h3><b>system_load_check()</b></h3>
<ul> <li>Calculate system load</li> <li>If load is too high shutdown bot.</li> <li>If load is ok, starting up bot</li>
</ul> <h3><b>connect_bot()</b></h3>
<p>Connect bot and initialize all timers.</p> <h3><b>check_before_start()</b></h3>
<p>Check configuration variables in Querybotmodule.pm and give answer if anything does not match or is missing.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2012 Marco Balmer &lt;marco@balmer.name&gt;</p>
<p>The Debian packaging is licensed under the GPL, see `/usr/share/common-licenses/GPL-3'.</p>
