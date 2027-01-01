---
title: "IRC::Utils(3)"
name: "irc-utils"
section: "3"
letter: "i"
url: "/docs/linux/man/3-irc-utils/"
description: "IRC::Utils – Common utilities for IRC-related tasks"
---

<p>IRC::Utils – Common utilities for IRC-related tasks</p> <h2>SYNOPSIS</h2>
<pre><code> use strict;
 use warnings;
 use IRC::Utils ':ALL';
 my $nickname = '^Lame|BOT[moo]';
 my $uppercase_nick = uc_irc($nickname);
 my $lowercase_nick = lc_irc($nickname);
 print "They're equivalent\n" if eq_irc($uppercase_nick, $lowercase_nick);
 my $mode_line = 'ov+b-i Bob sue stalin*!*@*';
 my $hashref = parse_mode_line($mode_line);
 my $banmask = 'stalin*';
 my $full_banmask = normalize_mask($banmask);
 if (matches_mask($full_banmask, 'stalin!joe@kremlin.ru')) {
     print "EEK!";
 }
 my $decoded = irc_decode($raw_irc_message);
 print $decoded, "\n";
 if (has_color($message)) {
    print 'COLOR CODE ALERT!\n";
 }
 my $results_hashref = matches_mask_array(\@masks, \@items_to_match_against);
 my $nick = parse_user('stalin!joe@kremlin.ru');
 my ($nick, $user, $host) = parse_user('stalin!joe@kremlin.ru');</code></pre><h2>DESCRIPTION</h2>
<p>The functions in this module take care of many of the tasks you are faced with when working with IRC. Mode lines, ban masks, message encoding and formatting, etc.</p> <h2>FUNCTIONS</h2> <h3>&quot;uc_irc&quot;</h3>
<p>Takes one mandatory parameter, a string to convert to IRC uppercase, and one optional parameter, the casemapping of the ircd (which can be <b>'rfc1459'</b>, <b>'strict-rfc1459'</b> or <b>'ascii'</b>. Default is <b>'rfc1459'</b>). Returns the IRC uppercase equivalent of the passed string.</p> <h3>&quot;lc_irc&quot;</h3>
<p>Takes one mandatory parameter, a string to convert to IRC lowercase, and one optional parameter, the casemapping of the ircd (which can be <b>'rfc1459'</b>, <b>'strict-rfc1459'</b> or <b>'ascii'</b>. Default is <b>'rfc1459'</b>). Returns the IRC lowercase equivalent of the passed string.</p> <h3>&quot;eq_irc&quot;</h3>
<p>Takes two mandatory parameters, IRC strings (channels or nicknames) to compare. A third, optional parameter specifies the casemapping. Returns true if the two strings are equivalent, false otherwise</p>

<pre> # long version
 lc_irc($one, $map) eq lc_irc($two, $map)
 # short version
 eq_irc($one, $two, $map)
</pre> <h3>&quot;parse_mode_line&quot;</h3>
<p>Takes a list representing an IRC mode line. Returns a hashref. Optionally you can also supply an arrayref and a hashref to specify valid channel modes (default: &quot;[qw(beI k l imnpstaqr)]&quot;) and status modes (default: &quot;{o =&gt; '@', h =&gt; '%', v =&gt; '+'}&quot;), respectively.</p>
<p>If the modeline couldn't be parsed the hashref will be empty. On success the following keys will be available in the hashref:</p>
<p><b>'modes'</b>, an arrayref of normalised modes;</p>
<p><b>'args'</b>, an arrayref of applicable arguments to the modes;</p>
<p>Example:</p>

<pre> my $hashref = parse_mode_line( 'ov+b-i', 'Bob', 'sue', 'stalin*!*@*' );
 # $hashref will be:
 {
    modes =&gt; [ '+o', '+v', '+b', '-i' ],
    args  =&gt; [ 'Bob', 'sue', 'stalin*!*@*' ],
 }
</pre> <h3>&quot;normalize_mask&quot;</h3>
<p>Takes one parameter, a string representing an IRC mask. Returns a normalised full mask.</p>
<p>Example:</p>

<pre> $fullbanmask = normalize_mask( 'stalin*' );
 # $fullbanmask will be: 'stalin*!*@*';
</pre> <h3>&quot;matches_mask&quot;</h3>
<p>Takes two parameters, a string representing an IRC mask and something to match against the IRC mask, such as a nick!user@hostname string. Returns a true value if they match, a false value otherwise. Optionally, one may pass the casemapping (see &quot;uc_irc&quot;), as this function uses &quot;uc_irc&quot; internally.</p> <h3>&quot;matches_mask_array&quot;</h3>
<p>Takes two array references, the first being a list of strings representing IRC masks, the second a list of somethings to test against the masks. Returns an empty hashref if there are no matches. Otherwise, the keys will be the masks matched, each value being an arrayref of the strings that matched it. Optionally, one may pass the casemapping (see &quot;uc_irc&quot;), as this function uses &quot;uc_irc&quot; internally.</p> <h3>&quot;unparse_mode_line&quot;</h3>
<p>Takes one argument, a string representing a number of mode changes. Returns a condensed version of the changes.</p>

<pre>  my $mode_line = unparse_mode_line('+o+o+o-v+v');
  $mode_line is now '+ooo-v+v'
</pre> <h3>&quot;gen_mode_change&quot;</h3>
<p>Takes two arguments, strings representing a set of IRC user modes before and after a change. Returns a string representing what changed.</p>

<pre>  my $mode_change = gen_mode_change('abcde', 'befmZ');
  $mode_change is now '-acd+fmZ'
</pre> <h3>&quot;parse_user&quot;</h3>
<p>Takes one parameter, a string representing a user in the form nick!user@hostname. In a scalar context it returns just the nickname. In a list context it returns a list consisting of the nick, user and hostname, respectively.</p> <h3>&quot;is_valid_chan_name&quot;</h3>
<p>Takes one argument, a channel name to validate. Returns true or false if the channel name is valid or not. You can supply a second argument, an array of characters of allowed channel prefixes. Defaults to &quot;['#', '&amp;']&quot;.</p> <h3>&quot;is_valid_nick_name&quot;</h3>
<p>Takes one argument, a nickname to validate. Returns true or false if the nickname is valid or not.</p> <h3>&quot;numeric_to_name&quot;</h3>
<p>Takes an IRC server numerical reply code (e.g. '001') as an argument, and returns the corresponding name (e.g. 'RPL_WELCOME').</p> <h3>&quot;name_to_numeric&quot;</h3>
<p>Takes an IRC server reply name (e.g. 'RPL_WELCOME') as an argument, and returns the corresponding numerical code (e.g. '001').</p> <h3>&quot;has_color&quot;</h3>
<p>Takes one parameter, a string of IRC text. Returns true if it contains any IRC color codes, false otherwise. Useful if you want your bot to kick users for (ab)using colors. :)</p> <h3>&quot;has_formatting&quot;</h3>
<p>Takes one parameter, a string of IRC text. Returns true if it contains any IRC formatting codes, false otherwise.</p> <h3>&quot;strip_color&quot;</h3>
<p>Takes one parameter, a string of IRC text. Returns the string stripped of all IRC color codes.</p> <h3>&quot;strip_formatting&quot;</h3>
<p>Takes one parameter, a string of IRC text. Returns the string stripped of all IRC formatting codes.</p> <h3>&quot;decode_irc&quot;</h3>
<p>This function takes a byte string (i.e. an unmodified IRC message) and returns a text string. Since the source encoding might have been UTF-8, you should store it with UTF-8 or some other Unicode encoding in your file/database/whatever to be safe. For a more detailed discussion, see &quot;ENCODING&quot;.</p>

<pre> use IRC::Utils qw(decode_irc);
 sub message_handler {
     my ($nick, $channel, $message) = @_;
     # not wise, $message is a byte string of unknown encoding
     print $message, &quot;\n&quot;;
     $message = decode_irc($what);
     # good, $message is a text string
     print $message, &quot;\n&quot;;
 }
</pre> <h2>CONSTANTS</h2>
<p>Use the following constants to add formatting and mIRC color codes to IRC messages.</p>
<p>Normal text:</p>

<pre> NORMAL
</pre>
<p>Formatting:</p>

<pre> BOLD
 UNDERLINE
 REVERSE
 ITALIC
 FIXED
</pre>
<p>Colors:</p>

<pre> WHITE
 BLACK
 BLUE
 GREEN
 RED
 BROWN
 PURPLE
 ORANGE
 YELLOW
 LIGHT_GREEN
 TEAL
 LIGHT_CYAN
 LIGHT_BLUE
 PINK
 GREY
 LIGHT_GREY
</pre>
<p>Individual non-color formatting codes can be cancelled with their corresponding constant, but you can also cancel all of them at once with &quot;NORMAL&quot;. To cancel the effect of color codes, you must use &quot;NORMAL&quot;. which of course has the side effect of cancelling all other formatting codes as well.</p>

<pre> $msg = 'This word is '.YELLOW.'yellow'.NORMAL.' while this word is'.BOLD.'bold'.BOLD;
 $msg = UNDERLINE.BOLD.'This sentence is both underlined and bold.'.NORMAL;
</pre> <h2>ENCODING</h2> <h3>Messages</h3>
<p>The only encoding requirement the IRC protocol places on its messages is that they be 8-bits and ASCII-compatible. This has resulted in most of the Western world settling on ASCII-compatible Latin-1 (usually Microsoft's CP1252, a Latin-1 variant) as a convention. Recently, popular IRC clients (mIRC, xchat, certain irssi configurations) have begun sending a mixture of CP1252 and UTF-8 over the wire to allow more characters without breaking backward compatibility (too much). They send CP1252 encoded messages if the characters fit within that encoding, otherwise falling back to UTF-8, and likewise autodetecting the encoding (UTF-8 or CP1252) of incoming messages. Since writing text with mixed encoding to a file, terminal, or database is not a good idea, you need a way to decode messages from IRC. &quot;decode_irc&quot; will do that.</p> <h3>Channel names</h3>
<p>The matter is complicated further by the fact that some servers allow non-ASCII characters in channel names. IRC modules generally don't explicitly encode or decode any IRC traffic, but they do have to concatenate parts of a message (e.g. a channel name and a message) before sending it over the wire. So when you do something like &quot;privmsg($channel, 'æði')&quot;, where $channel is the unmodified channel name (a byte string) you got from an earlier IRC message, the channel name will get double-encoded when concatenated with your message (a non-ASCII text string) if the channel name contains non-ASCII bytes.</p>
<p>To prevent this, you can't simply decode the channel name and then use it. '#æði' in CP1252 is not the same channel as '#æði' in UTF-8, since they are encoded as different sequences of bytes, and the IRC server only cares about the byte representation. Therefore, when using a channel name you got from the server (e.g. when replying to message), you should use the original byte string (before it has been decoded with &quot;decode_irc&quot;), and encode any other parameters (with &quot;encode_utf8&quot;) so that your message will be concatenated correctly. At some point, you'll probably want to print the channel name, write it to a log file or use it in a filename, so you'll eventually have to decode it, at which point the UTF-8 &quot;#æði&quot; and CP1252 &quot;#æði&quot; will have to be considered equivalent.</p>

<pre> use Encode qw(encode_utf8 encode);
 sub message_handler {
     # these three are all byte strings
     my ($nick, $channel, $message) = @_;
     # bad: if $channel has any non-ASCII bytes, they will get double-encoded
     privmsg($channel, 'æði');
     # bad: if $message has any non-ASCII bytes, they will get double-encoded
     privmsg('#æði', $message);
     # good: both are byte strings already, so they will concatenate correctly
     privmsg($channel, $message);
     # good: both are text strings (Latin1 as per Perl's default), so
     # they'll be concatenated correctly
     privmsg('#æði', 'æði');
     # good: similar to the last one, except now they're using UTF-8, which
     # means that the channel is actually not the same as above
     use utf8;
     privmsg('#æði', 'æði');
     # good: $channel and $msg_bytes are both byte strings
     my $msg_bytes = encode_utf8('æði');
     privmsg($channel, $msg_bytes);
     # good: $chan_bytes and $message are both byte strings
     # here we're sending a message to the utf8-encoded #æði
     my $utf8_bytes = encode_utf8('#æði');
     privmsg($utf8_bytes, $message);
     # good: $chan_bytes and $message are both byte strings
     # here we're sending a message to the cp1252-encoded #æði
     my $cp1252_bytes = encode('cp1252', '#æði');
     privmsg($cp1252_bytes, $message);
     # bad: $channel is in an undetermined encoding
     log_message(&quot;Got message from $channel&quot;);
     # good: using the decoded version of $channel
     log_message(&quot;Got message from &quot;.decode_irc($channel));
 }
</pre>
<p>See also Encode, perluniintro, perlunitut, perlunicode, and perlunifaq.</p> <h2>AUTHOR</h2>
<p>Hinrik Örn Sigurðsson &lt;hinrik.sig@gmail.com&gt; (&quot;Hinrik&quot; irc.perl.org, or &quot;literal&quot; @ FreeNode).</p>
<p>Chris &quot;BinGOs&quot; Williams &lt;chris@bingosnet.co.uk&gt;</p> <h2>SEE ALSO</h2>
<p>POE::Component::IRC</p>
<p>POE::Component::Server::IRC</p>
