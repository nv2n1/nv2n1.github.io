---
title: "mw(1)"
name: "mw"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mw/"
description: "mw – mutt-wizard - autoconfigure email accounts for neomutt and isync"
---

<p>mw – mutt-wizard - autoconfigure email accounts for neomutt and isync</p> <h2>SYNOPSIS</h2>
<pre><code>mw [ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p><b>mw</b> takes a user email account and sets up a terminal-based email interface for it with <b>neomutt.</b> This can include offline email with <b>isync/mbsync</b> and configs for <b>msmtp</b> for sending mail, and also passwords automatically encrypted and stored with <b>pass.</b></p> <h2>COMMANDS</h2>
<dl> 
<dt><b>-a your@email.com</b></dt> 
<dd>add an email address</dd> 
<dt><b>-l</b></dt> 
<dd>list all email accounts configured by mutt-wizard</dd> 
<dt><b>-d</b></dt> 
<dd>pick an already configured account and remove its configuration</dd> 
<dt><b>-D your@email.com</b></dt> 
<dd>remove a configured account without confirmation</dd> 
<dt><b>-y your@email.com</b></dt> 
<dd>download and upload mail for an email account</dd> 
<dt><b>-Y</b></dt> 
<dd>sync all email accounts</dd> 
<dt><b>-t 15</b></dt> 
<dd>toggle a cronjob that syncs your mail every 15 minutes (or any other number under 60)</dd> 
<dt><b>-T</b></dt> 
<dd>toggle a cronjob without specifying minutes between sync</dd> 
<dt><b>-r</b></dt> 
<dd>reorder account shortcut numbers</dd>
</dl> <h2>OPTIONS FOR ADDING ACCOUNTS</h2>
<p>These can be specified on the command line, otherwise, you will be prompted for what is necessary. mutt-wizard knows the IMAP/SMTP server information for most email providers, so specifying them is usually redundant.</p>
<dl> 
<dt><b>-u billy</b></dt> 
<dd>Account logon/username if required and different from email address.</dd> 
<dt><b>-n Billy</b></dt> 
<dd>Real name which will appear in emails. Should be put in quotes if multiple words.</dd> 
<dt><b>-m number</b></dt> 
<dd>Set a maximum number of messages to be stored offline.</dd> 
<dt><b>-i</b></dt> 
<dd>IMAP/POP server address</dd> 
<dt><b>-I</b></dt> 
<dd>IMAP/POP server port (assumed to be 993 for IMAP and 995 for POP if not specified)</dd> 
<dt><b>-s</b></dt> 
<dd>SMTP server address</dd> 
<dt><b>-S</b></dt> 
<dd>SMTP server port (assumed to be 465 if not specified)</dd> 
<dt><b>-x</b></dt> 
<dd>Account password. You will be prompted for the password interactively if this option is not given.</dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Force account creation and guess mailboxes without attempting to connect to server. Otherwise if connection cannot be made, the configured account settings will not be persistent.</dd> 
<dt><b>-o</b></dt> 
<dd>Create settings for an account to be used online only without mail syncing abilities. Without <b>-f</b> connection will still be attempted in setup to discover mailboxes.</dd> 
<dt><b>-p</b></dt> 
<dd>Add a Protonmail account. Protonmail Bridge must be installed and set up.</dd> 
<dt><b>-X</b></dt> 
<dd>When removing an email profile with either <i>-d</i> or <i>-D,</i> also delete the local mail (will not delete the mail on the server).</dd> 
<dt><b>-P</b></dt> 
<dd>Use POP protocol instead of IMAP. Requires <i>mpop</i> to download mail after configuration. Server details can still be given with the <i>-i</i> and <i>-I</i> options as if it were a IMAP.</dd>
</dl> <h2>DETAILS</h2>
<dl> 
<dt><b>mw-mailsync</b></dt> 
<dd>mutt-wizard calls a script <i>mw-mailsync</i> to sync mail. This script additionally indexes new mail with notmuch and gives you a notification if new mail has arrived. If you want to bypass its additional features, you can always just run <i>mbsync -a</i> to sync your mail directly.</dd> 
<dt><b>Mail location</b></dt> 
<dd>If the user chooses to keep offline email with <b>isync,</b> it will be kept in <i>~/.local/share/mail/.</i> <b>notmuch</b> can be used to index and search this mail by giving this directory when first running <b>notmuch setup.</b> If you have not set up notmuch before, mutt-wizard will automatically set it up in the background the first time you add an account.</dd> 
<dt><b>muttrc files</b></dt> 
<dd>mutt-wizard will create a muttrc file for each created account holding account-specific details. These will appear in <i>~/.config/mutt/accounts/</i> and can be edited by the user if needbe. Note that the mutt-wizard will also source these files and create the bindings to switch between them, and these will appear in your default <i>~/.config/mutt/muttrc</i> file.</dd> 
<dt><b>Mail deletion</b></dt> 
<dd>mutt-wizard's delete action will delete configuration files and <i>not</i> downloaded mail for safety (and time)'s sake. If you want to delete downloaded mail, do so manually by removing it from the directory above.</dd> 
<dt><b>Default settings</b></dt> 
<dd>The mutt-wizard has many default settings that focus on making it aesthetically pleasing and supplying more vim-like bindings. These can be found in <i>/usr/share/mutt-wizard/mutt-wizard.muttrc</i> and the default mailcap file can be found in <i>/usr/share/mutt-wizard/mailcap.</i> Any of these settings can be overwritten in <i>~/.config/mutt/muttrc,</i> but be mindful that your overriding binds should appear after the <i>mutt-wizard.muttrc</i> file is sourced.</dd> 
<dt><b>Detecting server settings</b></dt> 
<dd>mutt-wizard has a repository of email services and their server information kept in <i>/usr/share/mutt-wizard/domains.csv</i> which is used to automatically configure email settings. If your email provider is not found there, it will prompt you to input your email service's IMAP and SMTP server information which can usually be found by searching online. <p>If you would like to help develop mutt-wizard for others, you are invited to add this service information to <i>domains.csv</i> on mutt-wizard's Github &lt;https://github.com/lukesmithxyz/mutt-wizard&gt; or Gitlab &lt;https://gitlab.com/lukesmithxyz/mutt-wizard&gt; pages.</p> </dd> 
<dt><b>Gmail accounts</b></dt> 
<dd>Google will require you to allow &quot;less-secure&quot; (third party) applications or remove two-factor authentication in order to access their IMAP servers to download your mail. If you use Gmail, be sure to handle this before running mutt-wizard &lt;https://support.google.com/accounts/answer/6010255&gt;.</dd> 
<dt><b>Protonmail accounts</b></dt> 
<dd>Protonmail users must use the Protonmail Bridge &lt;https://protonmail.com/bridge/&gt; to access their IMAP and SMTP servers. This too should be configured before running mutt-wizard.</dd> 
<dt><b>Enterprise and university accounts</b></dt> 
<dd>Many universities and businesses might host their domain's email via Google or another service. This often requires a special IMAP/SMTP-specific password that you must generate and use. Again, mutt-wizard can handle these systems, but only once they've been set up.</dd> 
<dt><b>Password decryption</b></dt> 
<dd>mutt-wizard uses <i>pass</i> and therefore <i>gpg</i> to decrypt your passwords. Provided your GPG key has a password, this might mean that you will be prompted for your GPG password the first time you sync or send mail in a session. Once your password is cached, it might also expire later as well. <p>Because of this I strongly recommend the program <i>pam-gnupg</i> &lt;https://github.com/cruegge/pam-gnupg&gt; which automatically unlocks your GPG password on login and keeps it active, thus giving you, with mutt-wizard, secure access to all your email accounts on your system without ever having to input a password.</p> <p>If you don't want to use this program, you can also increase the cache time of an inputted GPG password with the <i>default-cache-ttl</i> and <i>max-cache-ttl</i> variables in your <i>gpg-agent.conf.</i></p> </dd>
</dl> <h2>MUTT-WIZARD'S NEOMUTT CONFIGURATION</h2>
<p>Here is a list of not only mutt-wizard's particular defaults, but what you need to get the most out of email accounts configured with mutt-wizard.</p>
<dl> 
<dt><b>Color</b></dt> 
<dd>The mutt-wizard's default settings add color to messages in the index and color mail details to make them easier to see. New mail, in addition to being marked by the typical N, will also be bold.</dd> 
<dt><b>Movement with h/j/k/l</b></dt> 
<dd>Use vim keys to move down <i>j</i> or up <i>k</i> in mail, while <i>l</i> opens mail, then the attachment view, then an attachment, while <i>h</i> is the reverse. While mail is open, go to next or previous mail with <i>J</i> and <i>K.</i> In the mail index, <i>d</i> and <i>u</i> go down and up by a half page and <i>gg</i> and <i>G</i> go to the very top and very bottom.</dd> 
<dt><b>Search mail</b></dt> 
<dd>If you have <b>notmuch</b> configured with your proper mail directory (see above), you may run <i>ctrl-f</i> to search for mail containing any given sequence. Even without notmuch, <i>L</i> limits mail, showing only those with the given sequence in the subject while <i>A</i> shows all mail (same as limiting to &quot;all&quot;).</dd> 
<dt><b>Deleting mail</b></dt> 
<dd><i>D</i> deletes mail, while <i>U</i> undeletes it (type in mail number to get to deleted mail). Note that <i>S</i> saves your mailbox, finalizing deletion. If you have a <i>Trash</i> box, deleted mail is moved there. If you want it to skip that and simply be deleted, comment out or remove the <i>set trash</i> line in that account's muttrc.</dd> 
<dt><b>Send mail</b></dt> 
<dd><i>m</i> creates a new mail message; <i>r</i> replies to the selected message; <i>R</i> replies all to the selected message and <i>f</i> forwards the selected message.</dd> 
<dt><b>Compose mail screen</b></dt> 
<dd>Once you write mail and save the buffer you will be brought to the compose screen. Press <i>a</i> to add attachments, use <i>s/t/c/b/d</i> to change the subject/to/CC/BCC/description. Press <i>S</i> to change the signature/encryption. Press <i>y</i> to send the mail.</dd> 
<dt><b>Saving and autocompleting email addresses with abook</b></dt> 
<dd>Install the optional dependency abook and you will be able to save the sender's email address with <i>a.</i> Once this is done, when you are typing in any email/contact prompt, you may press <i>Tab</i> to find contacts matching your input. Although abook is often used with mutt, it is also a useful program in its own right.</dd> 
<dt><b>Switching and moving mail between mailboxes</b></dt> 
<dd>The <i>g</i> key can be paired with several other keys to automatically move to another mailbox: gi: Inbox; gs: Sent; gd: Drafts; ga: Archive; gS: Spam; gj: Junk; gt: Trash. These bindings will only be present for accounts that have the boxes in question. Instead of <i>g,</i> you can also press <i>C</i> to copy mail or <i>M</i> to move mail to the same boxes.</dd> 
<dt><b>Switching between accounts</b></dt> 
<dd>mutt-wizard can configure as many as nine accounts each numbered by the lowest available number when configured. Press <i>i</i> followed by an account's number to change to that account: i2, i5, etc. <i>ctrl-b</i> to open a menu to select a url you want to open in you browser.</dd> 
<dt><b>Sidebar</b></dt> 
<dd>mutt-wizard enables the sidebar by default which displays your account's boxes with mail tallies. <i>B</i> will toggle the sidebar. Move up and down in it with <i>ctrl-k/j.</i> Open a box with <i>ctrl-o.</i></dd> 
<dt><b>More information</b></dt> 
<dd>Remember that you can press <i>?</i> at any time in neomutt to get a list of all key-bindings and functions. This list can also vary for different context menus.</dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Luke Smith &lt;luke@lukesmith.xyz&gt; originally in 2018.</p> <h2>LICENSE</h2>
<p>GPLv3</p> <h2>SEE ALSO</h2>
<p><b>mw-mailsync</b>(1), <b><a href="/docs/linux/man/1-neomutt/">neomutt</a></b>(1), <b>neomuttrc</b>(1) <b><a href="/docs/linux/man/1-mbsync/">mbsync</a></b>(1), <b><a href="/docs/linux/man/1-mpop/">mpop</a></b>(1), <b><a href="/docs/linux/man/1-msmtp/">msmtp</a></b>(1), <b>notmuch</b>(1), <b><a href="/docs/linux/man/1-abook/">abook</a></b>(1)</p>
