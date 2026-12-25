---

title: "sieve-filter(1)"
name: "sieve-filter"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sieve-filter/"
description: "sieve-filter – Pigeonhole's Sieve mailbox filter tool"
---

<p><b>sieve-filter</b> - Pigeonhole's Sieve mailbox filter tool</p>
<p>This tool is still experimental. Read this manual carefully, and backup any important mail before using this tool. Also note that some of the features documented here are not actually implemented yet; this is clearly indicated where applicable.</p> <h2>SYNOPSIS</h2>
<pre><code>sieve-filter [options] script-file
    source-mailbox [discard-action]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sieve-filter</b> command is part of Pigeonhole (<a href="/docs/linux/man/7-pigeonhole/">pigeonhole</a>(7)), which adds Sieve (RFC 5228) and ManageSieve (RFC 5804) support to Dovecot (<a href="/docs/linux/man/1-dovecot/">dovecot</a>(1)).</p>
<p>The Sieve language was originally meant for filtering messages upon delivery. However, there are occasions when it is desirable to filter messages that are already stored in a mailbox, for instance when a bug in a Sieve script caused many messages to be delivered incorrectly. Using the sieve-filter tool it is possible to apply a Sieve script on all messages in a particular <i>source-mailbox</i>, making it possible to delete messages, to store them in a different mailbox, to change their content, and to change the assigned IMAP flags and keywords. Attempts to send messages to the outside world are ignored by default for obvious reasons, but, using the proper command line options, it is possible to capture and handle outgoing mail as well.</p>
<p>If no options are specified, the sieve-filter command runs in a simulation mode in which it only prints what would be performed, without actually doing anything. Use the <b>-e</b> option to activate true script execution. Also, the <i>source-mailbox</i> is opened read-only by default, meaning that it normally always remains unchanged. Use the <b>-W</b> option to allow changes in the <i>source-mailbox</i>.</p>
<p>Even with the <b>-W</b> option enabled, messages in the <i>source-mailbox</i> are only potentially modified or moved to a different folder. Messages are never lost unless a <i>discard-action</i> argument other than <b>keep</b> (the default) is specified. If the Sieve filter decides to store the message in the <i>source-mailbox</i>, where it obviously already exists, it is never duplicated there. In that case, the IMAP flags of the original message can be modified by the Sieve interpreter using the <i>imap4flags</i> extension, provided that <b>-W</b> is specified. If the message itself is modified by the Sieve interpreter (e.g. using the <i>editheader</i> extension), a new message is stored and the old one is expunged. However, if <b>-W</b> is omitted, the original message is left untouched and the modifications are discarded.</p> <h2>CAUTION</h2>
<p>Although this is a very useful tool, it can also be very destructive when used improperly. A small bug in your Sieve script in combination with the wrong command line options could cause it to discard the wrong e-mails. And, even if the <i>source-mailbox</i> is opened in read-only mode to prevent such mishaps, it can still litter other mailboxes with spurious copies of your e-mails if your Sieve script decides to do so. Therefore, users are advised to read this manual carefully and to use the simulation mode first to check what the script will do. And, of course:</p>
<p><b>MAKING A BACKUP IS IMPERATIVE FOR ANY IMPORTANT MAIL!</b></p> <h2>OPTIONS</h2>
<p><b>-c</b> <i>config-file</i></p> <p>Alternative Dovecot configuration file path.</p> 

<p><b>-C</b></p> <p>Force compilation. By default, the compiled binary is stored on disk. When this binary is found during the next execution of <b>sieve-filter</b> and its modification time is more recent than the script file, it is used and the script is not compiled again. This option forces the script to be compiled, thus ignoring any present binary. Refer to <a href="/docs/linux/man/1-sievec/">sievec</a>(1) for more information about Sieve compilation.</p> 

<p><b>-d</b> <i>dump-file</i></p> <p>Causes a dump of the generated code to be written to the specified file. This is identical to the dump produced by <a href="/docs/linux/man/1-sieve-dump/">sieve-dump</a>(1). Using '-' as filename causes the dump to be written to <b>stdout</b>.</p> 

<p><b>-D</b></p> <p>Enable Sieve debugging.</p> 

<p><b>-e</b></p> <p>Turns on execution mode. By default, the sieve-filter command runs in simulation mode in which it changes nothing, meaning that no mailbox is altered in any way and no actions are performed. It only prints what would be done. Using this option, the sieve-filter command becomes active and performs the requested actions.</p> 

<p><b>-m</b> <i>default-mailbox</i></p> <p>The mailbox where the (implicit) <b>keep</b> Sieve action stores messages. This is equal to the <i>source-mailbox</i> by default. Specifying a different folder will have the effect of moving (or copying if <b>-W</b> is omitted) all kept messages to the indicated folder, instead of just leaving them in the <i>source-mailbox</i>. Refer to the explanation of the <i>source-mailbox</i> argument for more information on mailbox naming.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 

<p><b>-q</b> <i>output-mailbox</i> <b>[not implemented yet]</b></p> <p>Store outgoing e-mail into the indicated <i>output-mailbox</i>. By default, the sieve-filter command ignores Sieve actions such as redirect, reject, vacation and notify, but using this option outgoing messages can be appended to the indicated mailbox. This option has no effect in simulation mode. Flags of redirected messages are not preserved.</p> 

<p><b>-Q</b> <i>mail-command</i> <b>[not implemented yet]</b></p> <p>Send outgoing e-mail (e.g. as produced by redirect, reject and vacation) through the specified program. By default, the sieve-filter command ignores Sieve actions such as redirect, reject, vacation and notify, but using this option outgoing messages can be fed to the <b>stdin</b> of an external shell command. This option has no effect in simulation mode. Unless you really know what you are doing, <b>DO NOT USE THIS TO FEED MAIL TO SENDMAIL!</b>.</p> 

<p><b>-s</b> <i>script-file</i> <b>[not implemented yet]</b></p> <p>Specify additional scripts to be executed before the main script. Multiple <b>-s</b> arguments are allowed and the specified scripts are executed sequentially in the order specified at the command line.</p> 

<p><b>-u</b> <i>user/mask</i></p> <p>Run the <i>command</i> only for the given <i>user</i>. It's also possible to use '<b>*</b>' and '<b>?</b>' wildcards (e.g. -u *@example.org).</p> 

<p><b>-v</b></p> <p>Produce verbose output during filtering.</p> 

<p><b>-W</b></p> <p>Enables write access to the <i>source-mailbox</i>. This allows (re)moving the messages from the <i>source-mailbox</i>, changing their contents, and changing the assigned IMAP flags and keywords.</p> 

<p><b>-x</b> <i>auth_info</i></p> <p><i>auth_info</i> specifies additional conditions for the <b>user</b> command. The <i>auth_info</i> option string has to be given as <i>name</i> <b>=</b> <i>value</i> pair. For multiple conditions the <b>-x</b> option could be supplied multiple times.</p>
<p>Possible names for the <i>auth_info</i> are:</p>
<p><b>service</b></p> <p>The service for which the userdb lookup should be tested. The value may be the name of a service, commonly used with Dovecot. For example: <b>imap</b>, <b>pop3</b> or <b>smtp</b>.</p> 
<p><b>session</b></p> <p>Session identifier.</p> 
<p><b>lip</b></p> <p>The local IP address (server) for the test.</p> 
<p><b>rip</b></p> <p>The remote IP address (client) for the test.</p> 
<p><b>lport</b></p> <p>The local port, e.g. 143</p> 
<p><b>rport</b></p> <p>The remote port, e.g. 24567</p> 
<p><b>real_lip</b></p> <p>The local IP to which the client connected on this host.</p> 
<p><b>real_rip</b></p> <p>The remote IP where client connected from to this host.</p> 
<p><b>real_lport</b></p> <p>The local port to which client connected to to this host.</p> 
<p><b>real_rport</b></p> <p>The remote port from where the client connected from to this host.</p> 
<p><b>forward_&lt;field&gt;</b></p> <p>Field to forward as %{forward:field} to auth process.</p> 

 <h2>ARGUMENTS</h2>
<p><i>script-file</i></p> <p>Specifies the Sieve script to (compile and) execute.</p>
<p>Note that this tool looks for a pre-compiled binary file with a <i>.svbin</i> extension and with basename and path identical to the specified script. Use the <b>-C</b> option to disable this behavior by forcing the script to be compiled into a new binary.</p> 

<p><i>source-mailbox</i></p> <p>Specifies the source mailbox containing the messages that the Sieve filter will act upon.</p>
<p>This is the name of a mailbox, as visible to IMAP clients, except in UTF-8 format. The hierarchy separator between a parent and child mailbox is commonly '<b>/</b>' or '<b>.</b>', but this depends on your selected mailbox storage format and namespace configuration. The mailbox names may also require a namespace prefix.</p>
<p>This mailbox is not modified unless the <b>-W</b> option is specified.</p> 

<p><i>discard-action</i></p> <p>Specifies what is done with messages in the <i>source-mailbox</i> that where not kept or otherwise stored by the Sieve script; i.e. those messages that would normally be discarded if the Sieve script were executed at delivery. The <i>discard-action</i> parameter accepts one of</p>
<p>the following values:</p> <p><b>keep</b> (default) : Keep discarded messages in source mailbox.</p>  <p><b>move</b> <i>mailbox</i> : Move discarded messages to the indicated <i>mailbox</i>. This is for instance useful to move messages to a Trash mailbox. Refer to the explanation of the <i>source-mailbox</i> argument for more information on mailbox naming.</p>  <p><b>delete</b> : Flag discarded messages as \DELETED.</p>  <p><b>expunge</b> : Expunge discarded messages, meaning that these are removed irreversibly when the tool finishes filtering.</p> 
<p>When the <b>-W</b> option is not specified, the <i>source-mailbox</i> is immutable and the specified <i>discard-action</i> has no effect. This means that messages are at most <i>copied</i> to a new location. In contrast, when the <b>-W</b> is specified, messages that are successfully stored somewhere else by the Sieve script are <b>always</b> expunged from the <i>source-mailbox</i>, with the effect that these are thus <i>moved</i> to the new location. This happens irrespective of the specified <i>discard-action</i>. Remember: only discarded messages are affected by the specified <i>discard-action</i>.</p>

 <h2>EXIT STATUS</h2>
<p><b>sieve-filter</b> will exit with one of the following values:</p>
<p><b>0</b></p> <p>Sieve filter applied successfully. (EX_OK, EXIT_SUCCESS)</p> 

<p><b>64</b></p> <p>Command line usage error.</p> 

<p><b>65</b></p> <p>Data format error or operation is not possible.</p> 

<p><b>67</b></p> <p>User does not exist.</p> 

<p><b>68</b></p> <p>Input file, address or other resource does not exist.</p> 

<p><b>73</b></p> <p>Cannot create output file.</p> 

<p><b>75</b></p> <p>There was some temporary error, check logs.</p> 

<p><b>76</b></p> <p>Protocol error during remote host connection.</p> 

<p><b>77</b></p> <p>Permission error.</p> 

<p><b>78</b></p> <p>Configuration error.</p> 

<p><b>127</b></p> <p>Unknown error.</p> 
 <h2>FILES</h2>
<p><i>/etc/dovecot/dovecot.conf</i></p> <p>Dovecot's main configuration file.</p> 

<p><i>/etc/dovecot/conf.d/90-sieve.conf</i></p> <p>Sieve interpreter settings (included from Dovecot's main configuration file)</p> 
 <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dovecot/">dovecot</a>(1), <a href="/docs/linux/man/1-dovecot-lda/">dovecot-lda</a>(1), <a href="/docs/linux/man/1-sieve-dump/">sieve-dump</a>(1), <a href="/docs/linux/man/1-sieve-test/">sieve-test</a>(1), <a href="/docs/linux/man/1-sievec/">sievec</a>(1), <a href="/docs/linux/man/7-pigeonhole/">pigeonhole</a>(7)</p>
