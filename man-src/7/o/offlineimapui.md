---
title: "offlineimapui(7)"
name: "offlineimapui"
section: "7"
letter: "o"
url: "/docs/linux/man/7-offlineimapui/"
description: "offlineimapui – The User Interfaces"
---

<p>offlineimapui – The User Interfaces</p> <h2>DESCRIPTION</h2>
<p>OfflineIMAP comes with different UIs, each aiming its own purpose.</p> <h2>TTYUI</h2>
<p>TTYUI interface is for people running in terminals. It prints out basic status messages and is generally friendly to use on a console or xterm.</p> <h2>BASIC</h2>
<p>Basic is designed for situations in which OfflineIMAP will be run non-attended and the status of its execution will be logged.</p>
<p>This user interface is not capable of reading a password from the keyboard; account passwords must be specified using one of the configuration file options. For example, it will not print periodic sleep announcements and tends to be a tad less verbose, in general.</p> <h2>BLINKENLIGHTS</h2>
<p>Blinkenlights is an interface designed to be sleek, fun to watch, and informative of the overall picture of what OfflineIMAP is doing.</p>
<p>Blinkenlights contains a row of &quot;LEDs&quot; with command buttons and a log. The log shows more detail about what is happening and is color-coded to match the color of the lights.</p>
<p>Each light in the Blinkenlights interface represents a thread of execution — that is, a particular task that OfflineIMAP is performing right now. The colors indicate what task the particular thread is performing, and are as follows:</p>

<p>•Black</p> <pre>indicates that this light's thread has terminated; it will light up again
later when new threads start up.  So, black indicates no activity.</pre> 
<p>•Red (Meaning 1)</p> <pre>is the color of the main program's thread, which basically does nothing but
monitor the others.  It might remind you of HAL 9000 in 2001.</pre> 
<p>•Gray</p> <pre>indicates that the thread is establishing a new connection to the IMAP
server.</pre> 
<p>•Purple</p> <pre>is the color of an account synchronization thread that is monitoring the
progress of the folders in that account (not generating any I/O).</pre> 
<p>•Cyan</p> <pre>indicates that the thread is syncing a folder.</pre> 
<p>•Green</p> <pre>means that a folder's message list is being loaded.</pre> 
<p>•Blue</p> <pre>is the color of a message synchronization controller thread.</pre> 
<p>•Orange</p> <pre>indicates that an actual message is being copied.  (We use fuchsia for fake
messages.)</pre> 
<p>•Red (meaning 2)</p> <pre>indicates that a message is being deleted.</pre> 
<p>•Yellow / bright orange</p> <pre>indicates that message flags are being added.</pre> 
<p>•Pink / bright red</p> <pre>indicates that message flags are being removed.</pre> 
<p>•Red / Black Flashing</p> <pre>corresponds to the countdown timer that runs between synchronizations.</pre> <p>The name of this interfaces derives from a bit of computer history. Eric Raymond’s Jargon File defines blinkenlights, in part, as:</p>
 <pre>Front-panel diagnostic lights on a computer, esp. a dinosaur. Now that
dinosaurs are rare, this term usually refers to status lights on a modem,
network hub, or the like.</pre> <p>This term derives from the last word of the famous blackletter-Gothic sign in mangled pseudo-German that once graced about half the computer rooms in the English-speaking world. One version ran in its entirety as follows:</p>
 <pre>ACHTUNG!  ALLES LOOKENSPEEPERS!</pre>  <pre>Das computermachine ist nicht fuer gefingerpoken und mittengrabben.
Ist easy schnappen der springenwerk, blowenfusen und poppencorken
mit spitzensparken.  Ist nicht fuer gewerken bei das dumpkopfen.
Das rubbernecken sichtseeren keepen das cotten-pickenen hans in das
pockets muss; relaxen und watchen das blinkenlichten.</pre> <h2>QUIET</h2>
<p>It will output nothing except errors and serious warnings. Like Basic, this user interface is not capable of reading a password from the keyboard; account passwords must be specified using one of the configuration file options.</p> <h2>SYSLOG</h2>
<p>Syslog is designed for situations where OfflineIMAP is run as a daemon (e.g., as a systemd --user service), but errors should be forwarded to the system log. Like Basic, this user interface is not capable of reading a password from the keyboard; account passwords must be specified using one of the configuration file options.</p> <h2>MACHINEUI</h2>
<p>MachineUI generates output in a machine-parsable format. It is designed for other programs that will interface to OfflineIMAP.</p> <h2>SEE ALSO</h2> <pre>offlineimap(1)</pre>
