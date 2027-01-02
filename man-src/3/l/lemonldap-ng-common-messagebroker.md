---
title: "Lemonldap::NG::Common::MessageBroker(3)"
name: "lemonldap-ng-common-messagebroker"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-common-messagebroker/"
description: "Lemonldap::NG::Common::MessageBroker – Doc for MessageBroker classes"
---

<p>Lemonldap::NG::Common::MessageBroker – Doc for MessageBroker classes</p> <h2>DESCRIPTION</h2>
<p>Starting from 2.20.0, Lemonldap::NG dispatches its events to other nodes using messages sent by a <i>Lemonldap::NG::Common::MessageBroker</i> sub class.</p>
<p>By default, only 2 kind of messages are dispatched:</p>
<ul> <li><b>configuration updates</b>: each time a configuration is saved. <p>Note that default broker also adds such messages regularly following the &quot;chectTime&quot; value <i>(because it's not a real evant pub/sub system)</i>. This keep previous behavior.</p> </li> <li><b>session logouts</b>: whenever a session is terminated before it expires <i>(either because the user logged out or by action of an administrator)</i>. <p>Default broker just push this information on local node. Other will discover the end of session after local cache expiration <i>(max 10 minutes)</i>.</p> </li>
</ul>
<p>By default, LLNG uses only one channel, defined in &quot;eventQueueName&quot; configuration parameter.</p>
<p>During initialization, LLNG creates always 2 distinct objects:</p>
<ul> <li><b>a reader</b> which calls subscribe() for each channel and then check for messages every 5 seconds</li> <li><b>a writer</b> which send messages on channels</li>
</ul>
<p>The Lemonldap::NG::Hanlder::Main::MsgActions class contains actions to be launched when a message enter in the main events channel.</p> <h2>METHODS</h2>
<p>Except &quot;applyConf&quot;, all this methods must exist in a Message Broker.</p> <h3>new</h3>
<p>Constructor. Arguments:</p>
<ul> <li><b>$class</b><b></b>: class name</li> <li><b>$conf</b><b></b>: current LLNG configuration</li> <li><b>$logger</b><b></b>: a Lemonldap::NG::Common logger</li>
</ul> <h3>publish</h3>
<p>Method to insert an message. Arguments:</p>
<ul> <li><b>$self</b><b></b></li> <li><b>$channel</b><b></b>: the channel name</li> <li><b>$msg</b><b></b>: a hash reference containing the message</li>
</ul> <h3>subscribe</h3>
<p>Methode called during LLNG initialization for its message reader object. Arguments:</p>
<ul> <li><b>$self</b><b></b></li> <li><b>$channel</b><b></b>: the channel name</li>
</ul> <h3>getNextMessage</h3>
<p>Non blocking method that return a message in the given channel if one exists. Arguments:</p>
<ul> <li><b>$self</b><b></b></li> <li><b>$channel</b><b></b>: the channel name</li>
</ul> <h3>waitForNextMessage</h3>
<p>Blocking method that waits for a message in the given channel and return it. Arguments:</p>
<ul> <li><b>$self</b><b></b></li> <li><b>$channel</b><b></b>: the channel name</li>
</ul> <h3>applyConf</h3>
<p>Optional method called after configuration save. It is used only with default message broker to launch previous behavior: call all &quot;reload URLs&quot;.</p> <h2>MESSAGE FORMAT</h2>
<p>A message is a HASH reference. A message in the main event channel must contain a key &quot;<b>action</b>&quot;. This key is used by Lemonldap::NG::Hanlder::Main::MsgActions to launch the corresponding method.</p>
<ul> <li><b>Configuration update</b>  <pre>  {
    action =&gt; 'newConf'
  }
    </pre> </li> <li><b>Session end</b>  <pre>  {
    action =&gt; 'unlog',
    id =&gt; '&lt;configuration id to be removed from local cache&gt;'
  }
    </pre> </li>
</ul> <h2>SEE ALSO</h2>
<p>Lemonldap::NG::Manager, Lemonldap::NG::Portal, Lemonldap::NG::Handler</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
