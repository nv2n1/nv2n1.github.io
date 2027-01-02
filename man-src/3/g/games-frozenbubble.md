---
title: "Games::FrozenBubble(3)"
name: "games-frozenbubble"
section: "3"
letter: "g"
url: "/docs/linux/man/3-games-frozenbubble/"
description: "Games::FrozenBubble – arcade/reflex game - THIS IS A BETA VERSION"
---

<p>Games::FrozenBubble – arcade/reflex game - THIS IS A BETA VERSION</p> <h2>TIPS</h2>
<p>During net/lan game choose, there is a chat system. Here are the available keys and tips:</p>
<dl> 
<dt>just type and hit enter to send a message</dt> 
 
<dt>page up and page down allow you to view history as in IRC programs</dt> 
 
<dt>arrow up and down allow you to recall previous messages you've sent</dt> 
 
<dt>the TAB key triggers nick completion on listening players</dt> 
 
<dt>in the pre-game chat, the following commands are available:</dt> 
<dd> <pre>    /me &lt;action&gt;: sends an action message instead of sending a regular message
    /nick &lt;new_nick&gt;: change your nick
    /server: query the name of the server you're connected to
    /fs: toggle fullscreen
    /list: view list of listening players
    /geolocate: geolocate yourself again
    /autokick &lt;nick&gt; [&lt;text&gt;]: add/remove that nick to autokick list
    </pre> </dd> 
<dt>in the in-game chat, the following commands are available:</dt> 
<dd> <pre>    /kick &lt;nick&gt; [&lt;text&gt;]: kick a joiner from your game (if you're
                           creator), optionally with an explanatory text
    </pre> </dd>
</dl>
<p>During a game, the following default key shortcuts are available:</p>
<dl> 
<dt>TAB: next playlist music (if sound available and when playlist is used)</dt> 
 
<dt>F11: toggle music</dt> 
 
<dt>F12: toggle sound</dt> 
 
<dt>Keypad Minus: lower music/sound volume</dt> 
 
<dt>Keypad Plus: raise music/sound volume</dt> 

</dl>
<p>When in multiplayer with 3+ players:</p>
<dl> 
<dt>F1: send malus to top left player</dt> 
 
<dt>F2: send malus to top right player</dt> 
 
<dt>F3: send malus to bottom left player</dt> 
 
<dt>F4: send malus to bottom right player</dt> 
 
<dt>F10: send malus to all opponents</dt> 

</dl>
<p>Notice: you can see who you attack because the F1..F4 little text next to the player turns white - you can see who is attacking by the presence of the small pinguins of the opponent on the left of your igloo.</p> <h2>TROUBLESHOOTING</h2> <h3>Having problems running Frozen Bubble?</h3>
<p>If you are colourblind, we already have what you're looking for: please use the &quot;-cb&quot;commandline parameter, and bubbles will be printed with little geometrical symbols inside.</p> <h3>Fix your problems</h3>
<p>Most of the problems you can encounter with Frozen-Bubble don't require contacting us directly, and actually we can't fix most of them.</p>
<p>First, please notice that we have developed this software on the GNU/Linux platform. There are ports to other operating systems, but we can't and don't want to support them. If you happen to be using Frozen-Bubble on FreeBSD, NetBSD, Windows or Mac OS X, please contact the authors of this &quot;port&quot; if you have trouble installing/running/whatever. Thank you.</p>
<p>Then, if you use Linux and installed a package provided by your distribution, you have to contact the guys of your distribution. We don't know the intrinsics of every Linux distributions and neither the patches they have applied to Frozen-Bubble when packaging.</p> <h3>Troubleshoot most common problems on GNU/Linux</h3>
<p>First, please notice that we are not a GNU/Linux vendor, we are not Debian, Red Hat, Ubuntu, Mandriva or Gentoo. So if you can't install it with apt-get, emerge, urpmi, yum or whatever, or if you managed to install it but it won't start or won't run properly, there are much higher chances this is a problem with your vendor, not with us. Try to think before contacting us: is your problem really with our software? or with how your vendor compiled/integrated it with the system?</p>
<p>Now, to ease your life, we provide links to common problems you may encounter.</p>
<dl> 
<dt>&quot;...cannot handle TLS data...&quot; message at startup</dt> 
<dd>It seems this is related with buggy or badly installed nvidia drivers. Debian has a bugreport and a fix (&lt;http://bugs.debian.org/cgi-bin/bugreport.cgi?bug=223096&gt;) for this one.</dd> 
<dt>&quot;Can't locate SDL.pm in @INC...&quot; message at startup</dt> 
<dd>Either you didn't install sdlperl, or you installed it at the wrong location. Check where the file <i>SDL.pm</i> was installed on your system and what is the @INC search path of perl, there are chances they don't match.  <pre>    perl -e 'print join(&quot;\n&quot;, @INC)
    </pre> </dd> 
<dt>crash with a &quot;SIGILL&quot; when trying to start a new game</dt> 
<dd>You're probably using buggy &quot;SDL-1.2.6&quot; on an Intel processor; please update to &quot;SDL-1.2.7&quot; or more recent.</dd> 
<dt>&quot;Not a HASH reference at /usr/games/frozen-bubble line 310&quot; message at startup</dt> 
<dd>It seems that you're using an incompatible (too recent) version of perl-SDL on FB1. Either downgrade or apply this patch. &lt;http://www.frozen-bubble.org/perl-SDL.patch&gt;</dd>
</dl>
<p>If you have more to add, you may want to contact us: &quot;contact2 ＠ frozen-bubble.org&quot;, &lt;http://sdlperl.ath.cx/projects/SDLPerl/query?component=FrozenBubble&gt;</p> <h2>FREQUENTLY ASKED QUESTIONS</h2> <h3>Help! I am unable to download Frozen-Bubble from your website!</h3>
<p>Uh, the downloads page (&lt;http://www.frozen-bubble.org/downloads/&gt;) should be fairly understandable…</p>
<p>If you're using Windows, or Mac OS X, read the <i>Ports</i> section of the downloads page (&lt;http://www.frozen-bubble.org/downloads/#Ports&gt;)! man, you can do it, I am sure you can, don't quit trying so fast!</p> <h3>Help! Frozen-Bubble doesn't work!</h3>
<p>Easy, go to the troubleshooting page (&lt;http://www.frozen-bubble.org/troubleshooting/&gt;). And don't forget we <b>don't know</b> your system or distribution, help yourself or ask your vendor.</p> <h3>Hey, why not porting Frozen-Bubble to &lt;my favorite phone or whatever&gt;?</h3>
<p>Simple! Because we aren't interested in this. Ask the authors of other ports, maybe they will be. But no use emailing us about it. Thanks.</p> <h3>I'd suggest adding mouse aiming to the game</h3>
<p>Yes, but, see, it would not be fair to players using keyboard, because mouse aiming is analog-based, whereas keys are not. So, no mouse, sorry.</p> <h3>My joystick doesn't work!</h3>
<p>If you're not using Linux, sorry we don't know and support your system.</p>
<p>If you're using Linux, maybe we can help. When trying to use your joystick in Frozen-Bubble, if nothing comes up, most probably your joystick isn't configured correctly (or supported in Linux), use &quot;--joysticks-info&quot; commandline parameter to verify that FB detects your joystick properly: if it does, information about your joystick(s) will be printed in console on startup, and you should have no problem using your joystick in FB - just trigger a direction or a button in the &quot;change keys&quot; dialog; if not, try to load the proper kernel modules etc - for example, the kernel module &quot;joydev&quot; is needed for all joysticks, but it is sometimes not automatically loaded when plugging in a joystick (even in modern distros and with USB joysticks) - after loading this kernel module, retry in FB.</p> <h3>Special keys</h3>
<p>In the 3p/4p/5p network game, you can see F1, F2, F3 and F4 printed in the game screen - one function key per remote player. These keys allow you to aim at a particular remote player instead of everyone at the same time. Indeed, by default, when you create malus bubbles to be sent to your opponents (by exploding a larger group or when bubbles were sticked to exploding bubbles), they are distributed evenly among all of the (living) opponents. If you hit the, say, F2 key before (you can verify you did because F2 is then printed in white on the game screen), next time you will create malus bubbles, they will all be sent to the top-right opponent. This feature can allow you to team up or to aim at the strongest opponent. You can hit F10 to request back an evenly distribution. Notice that when using at least version 2.1.0, you can see who's attacking you at any time by looking at at pinguins left to your igloo (&lt;http://www.frozen-bubble.org/data/fb2.1-attackmaterialized.png&gt;).</p>
<p>The keys F11 and F12 are also useful (version 2.1.0 minimum): F11 allows one to toggle the music, and F12 allows one to toggle the sound (music plus sound effects). Additionally, keypad's minus and plus keys allow to alter sound volume.</p> <h3>It is a shame, I cannot toggle sound in the game!</h3>
<p>Easy, read the &quot;Special keys&quot; FAQ item.</p> <h3>Why not 2 or more players on the same computer, and still a 3/4/5 player game in network?</h3>
<p>Because in 3p/4p/5p game, there is room for only one player with full size graphics. For the other players, the graphics are smaller (&lt;http://www.frozen-bubble.org/downloads/data/fb2-5p.png&gt;), so more than one local player is not possible.</p> <h3>What are chain reactions?</h3>
<p>When you pop some bubbles, and another bubble was being held up by the bubbles you popped, that other bubble falls and becomes a malus bubble. In chain reaction mode, that other bubble can also rise up and pop some other bubbles, if you have a pair of bubbles on your screen that are the same color as it with a free position next to it. This might, in turn, release more bubbles, which can also rise up and pop pairs of their own color, in a big chain reaction. Let's illustrate that:</p>
<dl> 
<dt>1. First, you pop some bubbles of the same color, yellow in our example, which release some extra bubbles of a different color (black and purple).</dt> 
<dd>&lt;http://www.frozen-bubble.org/data/cr1-0.png&gt;</dd> 
<dt>2. The purple bubble just falls. The black bubble would fall too, but this is chain-reaction mode. So instead of falling, the black bubble sees a group of other black bubble with a free position next to it, and swoops back up to be with them.</dt> 
<dd>&lt;http://www.frozen-bubble.org/data/cr1-1.png&gt;</dd> 
<dt>3. The black bubbles pop, releasing several other bubbles. The orange bubble sees a group of other orange bubbles with a free position next to it, and swoops back up to be with them.</dt> 
<dd>&lt;http://www.frozen-bubble.org/data/cr1-2.png&gt;</dd> 
<dt>4. The orange bubbles pop, releasing a couple of other bubbles.</dt> 
<dd>&lt;http://www.frozen-bubble.org/data/cr1-3.png&gt;</dd> 
<dt>5. But there are no more groups for these bubbles, so the chain reaction is over.</dt> 
<dd>&lt;http://www.frozen-bubble.org/data/cr1-4.png&gt;</dd>
</dl> <h3>What's single player targetting?</h3>
<p>Easy, read the &quot;Special keys&quot; FAQ item.</p> <h3>Can I meet the game designers or other players on IRC?</h3>
<p>Sure! Please join the IRC channel &quot;#fb2-en&quot; for English, or &quot;#fb2-fr&quot; for French, on irc.freenode.net (&lt;http://freenode.net/&gt;) - though we're rarely there. Best is to send a mail.</p> <h2>CONTRIBUTE</h2>
<p>Talk to FROGGS or kthakore on #sdl irc.perl.org.</p>
<p>Fork and hack on &lt;http://github.com/kthakore/frozen-bubble&gt;</p>
