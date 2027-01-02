---
title: "RiveScript::WD(3)"
name: "rivescript-wd"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rivescript-wd/"
description: "RiveScript::WD – RiveScript 2.00 Working Draft (2014/11/30)"
---

<p>RiveScript::WD – RiveScript 2.00 Working Draft (2014/11/30)</p> <h2>DESCRIPTION</h2>
<p>This document details the standards for the RiveScript scripting language. The purpose of this document is that interpreters for RiveScript could be written in various programming languages that would meet the standards for the RiveScript language itself.</p>
<p>The most current version of this document is at http://www.rivescript.com/wd/RiveScript.html</p> <h2>INTRODUCTION</h2>
<p>RiveScript is an interpreted scripting language for giving responses to chatterbots and other intelligent chatting entities in a simple trigger/reply format. The scripting language is intended to be simplistic and easy to learn and manage.</p> <h2>VOCABULARY</h2>
<dl> 
<dt>RiveScript</dt> 
<dd>RiveScript is the name of the scripting language that this document explains.</dd> 
<dt>Interpreter</dt> 
<dd>The RiveScript interpreter is a program or library in another programming language that loads and parses a RiveScript document.</dd> 
<dt>RiveScript Document</dt> 
<dd>A RiveScript Document is a text file containing RiveScript code.</dd> 
<dt>Bot</dt> 
<dd>A Bot (short for robot) is the artificial entity that is represented by an instance of a RiveScript Interpreter object. That is, when you create a new Interpreter object and load a set of RiveScript Documents, that becomes the &quot;brain&quot; of the bot.</dd> 
<dt>Bot Variable</dt> 
<dd>A variable that describes the bot, such as its name, age, or other details you want to define for the bot.</dd> 
<dt>Client Variable</dt> 
<dd>A variable that the bot keeps about a specific client, or user of the bot. Usually as the client tells the bot information about itself, the bot could save this information into Client Variables and recite it later.</dd>
</dl> <h2>FORMAT</h2>
<p>A RiveScript document should be parsed line by line, and preferably arranged in the interpreter's memory in an efficient way.</p>
<p>The first character on each line should be the &quot;command&quot;, and the rest of the line is the command's &quot;arguments&quot;. The &quot;command&quot; should be a single character that is not a number or a letter.</p>
<p>In its most simple form, a valid RiveScript trigger/response pair looks like this:</p>

<pre>  + hello bot
  - Hello, human.
</pre> <h2>WHITESPACE</h2>
<p>A RiveScript interpreter should ignore leading and trailing whitespace characters on any line. It should also ignore whitespace characters surrounding individual arguments of a RiveScript command, where applicable. That is to say, the following two lines should be interpreted as being exactly the same:</p>

<pre>  ! global debug = 1
  !    global    debug=    1
</pre> <h2>COMMANDS</h2> <h3>! DEFINITION</h3>
<p>The &quot;!&quot; command is for defining variables within RiveScript. It's used to define information about the bot, define global arrays that can be used in multiple triggers, or override interpreter globals such as debug mode.</p>
<p>The format of the &quot;!&quot; command is as follows:</p>

<pre>  ! type name = value
</pre>
<p>Where &quot;type&quot; is one of &quot;version, global, var, array, sub,&quot; or &quot;person&quot;. The &quot;name&quot; is the name of the variable being defined, and &quot;value&quot; is the value of said variable.</p>
<p>Whitespace surrounding the &quot;=&quot; sign should be stripped out.</p>
<p>Setting a value to &quot;&lt;undef&gt;&quot; will undefine the variable (deleting it or uninitializing it, depending on the implementation).</p>
<p>The variable types supported are detailed as follows:</p>
<p><i>version</i></p>
<p>It's highly recommended practice that new RiveScript documents explicitly define the version of RiveScript that they are following. RiveScript 2.00 has some compatibility issues with the old 1.x line (see &quot;REVERSE COMPATIBILITY&quot;). Newer RiveScript versions should encourage that RiveScript documents define their own version numbers.</p>

<pre>  ! version = 2.00
</pre>
<p><i>global</i></p>
<p>This should override a global variable at the interpreter level. The obvious variable name might be &quot;debug&quot; (to enable/disable debugging within the RiveScript interpreter).</p>
<p>The interpreter should take extra care not to allow reserved globals to be overridden by this command in ways that might break the interpreter.</p>
<p>Examples:</p>

<pre>  ! global debug = 1
</pre>
<p><i>var</i></p>
<p>This should define a &quot;bot variable&quot; for the bot. This should only be used in an initialization sense; that is, as the interpreter loads the document, it should define the bot variable as it reads in this line. If you'd want to redefine or alter the value of a bot variable, you should do so using a tag inside of a RiveScript document (see &quot;TAGS&quot;).</p>
<p>Examples:</p>

<pre>  ! var name      = RiveScript Bot
  ! var age       = 0
  ! var gender    = androgynous
  ! var location  = Cyberspace
  ! var generator = RiveScript
</pre>
<p><i>array</i></p>
<p>This will create an array of strings, which can then be used later in triggers (see &quot;+ TRIGGER&quot;). If the array contains single words, separating the words with a space character is fine. If the array contains items with multiple words in them, separate the entries with a pipe symbol (&quot;|&quot;).</p>
<p>Examples:</p>

<pre>  ! array colors = red green blue cyan magenta yellow black white orange brown
  ! array be     = is are was were
  ! array whatis = what is|what are|what was|what were
</pre>
<p>Arrays have special treatment when spanned over multiple lines. Each extension of the array data is treated individually. For example, to break an array of many single-words into multiple lines of RiveScript code:</p>

<pre>  ! array colors = red green blue cyan
  ^ magenta yellow black white
  ^ orange brown
</pre>
<p>The data structure pulled from that code would be identical to the previous example above for this array.</p>
<p>Since each extension line is processed individually, you can combine the space-delimited and pipe-delimited formats. In this case, we can add some color names to our list that have multiple words in them.</p>

<pre>  ! array colors = red green blue cyan magenta yellow
  ^ light red|light green|light blue|light cyan|light magenta|light yellow
  ^ dark red|dark green|dark blue|dark cyan|dark magenta|dark yellow
  ^ white orange teal brown pink
  ^ dark white|dark orange|dark teal|dark brown|dark pink
</pre>
<p>Finally, if your array consists of almost entirely single-word items, and you want to add in just one multi-word item, but don't want to require an extra line of RiveScript code to accomplish this, just use the &quot;\s&quot; tag where you need spaces to go.</p>

<pre>  ! array blues = azure blue aqua cyan baby\sblue sky\sblue
</pre>
<p><i>sub</i></p>
<p>The &quot;sub&quot; variables are for defining substitutions that should be run against the client's message before any attempts are made to match it to a reply.</p>
<p>The interpreter should do the minimum amount of formatting possible on the client's message until after it has been passed through all the substitution patterns.</p>
<p><b>NOTE:</b> Spaces are allowed in both the variable name and the value fields.</p>
<p>Examples:</p>

<pre>  ! sub what's  = what is
  ! sub what're = what are
  ! sub what'd  = what did
  ! sub a/s/l   = age sex location
  ! sub brb     = be right back
  ! sub afk     = away from keyboard
  ! sub l o l   = lol
</pre>
<p><i>person</i></p>
<p>The &quot;person&quot; variables work a lot like &quot;sub&quot;s do, but these are run against the bot's response, specifically within &quot;&lt;person&gt;&quot; tags (See &quot;TAGS&quot;).</p>
<p>Person substitutions should swap first- and second-person pronouns. This is so that ex. if the client asks the bot a direct question using &quot;you&quot; when addressing the bot, if the bot uses the client's message in the response it should swap &quot;you&quot; for &quot;I&quot;.</p>
<p>Examples:</p>

<pre>  ! person you are = I am
  ! person i am    = you are
  ! person you     = I
  ! person i       = you
</pre> <h3>&gt; LABEL</h3>
<p>The &quot;&gt;&quot; and &quot;&lt;&quot; commands are for defining a subset of your code under a certain label. The label command takes between one and three arguments. The first argument defines the type of the label, which is one of &quot;begin, topic,&quot; or &quot;object&quot;. The various types are as follows.</p>
<p><i>begin</i></p>
<p>This is a special label used with the &quot;BEGIN block&quot;. Every message the client sends to the bot gets passed through the Begin Statement first, and the response in there determines whether or not to get an actual reply.</p>
<p>Here's a full example of the Begin Statement.</p>

<pre>  &gt; begin
    + request
    - {ok}
  &lt; begin
</pre>
<p>In the &quot;BEGIN block&quot;, the trigger named &quot;&quot;request&quot;&quot; is called by the interpreter, and it should return the tag &quot;&quot;{ok}&quot;&quot; to tell the interpreter that it's OK to get a real reply. This way the bot could have a &quot;maintenance mode,&quot; or could filter the results of your trigger based on a variable.</p>
<p>Here's a maintenance mode example:</p>

<pre>  &gt; begin
    + request
    * &lt;id&gt; eq &lt;bot master&gt; =&gt; {ok} // Always let the bot master get a reply
    * &lt;env maint&gt; eq true  =&gt; Sorry, I'm not available for chat right now!
    - {ok}
  &lt; begin
  // Allow the owner to change the maintenance mode
  + activate maintenance mode
  * &lt;id&gt; eq &lt;bot master&gt; =&gt; &lt;env maint=true&gt;Maintenance mode activated.
  - You're not my master! You can't tell me what to do!
  + deactivate maintenance mode
  * &lt;id&gt; eq &lt;bot master&gt; =&gt; &lt;env maint=false&gt;Maintenance mode deactivated.
  - Only my master can deactivate maintenance mode!
</pre>
<p>With this example, if the global variable &quot;maint&quot; is set to &quot;true&quot;, the bot will always reply &quot;Sorry, I'm not available for chat right now!&quot; when a user sends it a message -- unless the user is the bot's owner.</p>
<p>Here is another example that will modify the response formatting based on a bot variable called &quot;mood,&quot; to simulate humanoid moods for the bot:</p>

<pre>  &gt; begin
    + request
    * &lt;get mood&gt; == happy =&gt; {ok} :-)
    * &lt;get mood&gt; == sad   =&gt; {lowercase}{ok}{/lowercase}
    * &lt;get mood&gt; == angry =&gt; {uppercase}{ok}{/uppercase}
    - {ok}
  &lt; begin
</pre>
<p>In this example the bot will use smiley faces when it's happy, reply in all lowercase when it's sad, or all uppercase when it's angry. If its mood doesn't fall into any of those categories, it replies normally.</p>
<p>Here is one last example: say you want your bot to interview its users when they first talk to it, by asking them for their name:</p>

<pre>  &gt; begin
    + request
    * &lt;get name&gt; == undefined =&gt; {topic=newuser}{ok}
    - {ok}
  &lt; begin
  &gt; topic newuser
    + *
    - Hello! My name is &lt;bot name&gt;! I'm a robot. What's your name?
    + _
    % * what is your name
    - &lt;set name=&lt;formal&gt;&gt;Nice to meet you, &lt;get name&gt;!{topic=random}
  &lt; topic
</pre>
<p>Begin blocks are <b>optional!</b> They are not required. You only need to manually define them if you need to do any &quot;pre-processing&quot; or &quot;post-processing&quot; on the user's message or the bot's response. Having no begin block is the same as having a super basic begin block, which always returns &quot;{ok}&quot;.</p>
<p><i>topic</i></p>
<p>A topic is a smaller set of responses to which the client will be bound until the topic is changed to something else. The default topic is &quot;random&quot;.</p>
<p>The &quot;topic&quot; label only requires one additional argument, which is the name of the topic. The topic's name should be one word and lowercase.</p>
<p>Example:</p>

<pre>  + i hate you
  - Well then, I won't talk to you until you take that back.{topic=apology}
  &gt; topic apology
    + *
    - I won't listen to you until you apologize for being mean to me.
    - I have nothing to say until you say you're sorry.
    + (sorry|i apologize)
    - Okay. I guess I'll forgive you then.{topic=random}
  &lt; topic
</pre>
<p>Topics are able to &quot;include&quot; and &quot;inherit&quot; triggers that belong to a different topic. When a topic &quot;includes&quot; another topic, it means that the triggers in another topic are made available in the topic that did the inclusion (hereby called the &quot;source topic&quot;, which includes triggers from the &quot;included topic&quot;).</p>
<p>When a topic inherits another topic, it means that the entire collection of triggers of the source topic <i>and</i> any included topics, will have a higher matching priority than the inherited topics.</p>
<p>See &quot;Sorting +Triggers&quot; to see how triggers are sorted internally. The following example shows how includes and inheritance works:</p>

<pre>  // This is in the default &quot;random&quot; topic and catches all non-matching
  // triggers.
  + *
  - I'm afraid I don't know how to reply to that!
  &gt; topic alpha
    + alpha trigger
    - Alpha's response.
  &lt; topic
  &gt; topic beta
    + beta trigger
    - Beta's response.
  &lt;
  &gt; topic gamma
    + gamma trigger
    - Gamma's response.
  &lt; topic
  &gt; topic delta
    + delta trigger
    - Delta's response.
    + *
    - You can't access any other triggers! Haha!
  &lt; topic
</pre>
<p>These are all normal topics. Alpha, beta, and gamma all have a single trigger corresponding to their topic names. If the user were put into one of these topics, this is the only trigger available. Anything else would give them a &quot;NO REPLY&quot; error message. They are unable to match the &quot;*&quot; trigger at the top, because that trigger belongs to the &quot;&quot;random&quot;&quot; topic, and they're not in that topic.</p>
<p>Now let's see how we can pair these topics up with includes and inheritance.</p>

<pre>  &gt; topic ab includes alpha
    + hello bot
    - Hello human!
  &lt; topic
  // Matching order:
  alpha trigger
  hello bot
</pre>
<p>If the user were put into topic &quot;&quot;ab&quot;&quot;, they could match the trigger &quot;hello bot&quot; as well as the trigger &quot;alpha trigger&quot;, as if they were both in the same topic.</p>
<p>Note that in the matching order, &quot;alpha trigger&quot; is at the top: this is because it is the longest trigger. If the user types &quot;alpha trigger&quot;, the interpreter knows that &quot;alpha trigger&quot; does not belong to the topic &quot;ab&quot;, but since &quot;ab&quot; includes triggers from &quot;alpha&quot;, the interpreter searches there and finds the trigger. Then it gives the user the correct reply of &quot;Alpha's response.&quot;</p>

<pre>  &gt; topic abc includes alpha beta
    + how are you
    - Good, how are you?
  &lt; topic
  // Matching order:
  how are you
  alpha trigger
  beta trigger
</pre>
<p>In this case, &quot;how are you&quot; is on the top of the matching list because it has three words, then &quot;alpha trigger&quot; and &quot;beta trigger&quot; -- &quot;alpha trigger&quot; is first because it is longer than &quot;beta trigger&quot;, even though they both have 2 words.</p>
<p>Now consider this example:</p>

<pre>  &gt; topic abc includes alpha beta
    + how are you
    - Good, how are you?
    + *
    - You matched my star trigger!
  &lt; topic
  // Matching order:
  how are you
  alpha trigger
  beta trigger
  *
</pre>
<p>Notice what happened here: we had a trigger of simply &quot;*&quot; in the &quot;abc&quot; topic - &quot;*&quot; is the fallback trigger which matches anything that wasn't matched by a better trigger. But this trigger is at the end of our matching list! This is because the triggers available in the &quot;alpha&quot; and &quot;beta&quot; topics are included in the &quot;abc&quot; topic, meaning they all share the same &quot;space&quot; when the triggers are sorted. Since &quot;*&quot; has the lowest sort priority, it ends up at the very end of the collective list.</p>
<p>What if we want &quot;*&quot;, or any other short trigger, to match in our current topic before anything in an included topic? We need to &quot;inherit&quot; another topic. Consider this:</p>

<pre>  &gt; topic abc inherits alpha beta
    + how are you
    - Good, how are you?
    + *
    - You matched my star trigger!
  &lt; topic
  // Matching order:
  how are you
  *
  alpha trigger
  beta trigger
</pre>
<p>Now the &quot;*&quot; trigger is the second on the matching list. Because &quot;abc&quot; <i>inherits</i> alpha and beta, it means that the collection of triggers inside &quot;abc&quot; are sorted independently, and <i>then</i> the triggers of alpha and beta are sorted. So this way every trigger in &quot;abc&quot; inherits, or <i>overrides</i>, all triggers in the inherited topics.</p>
<p>Of course, using a &quot;*&quot; trigger in a topic that inherits other topics is useless, because you could just leave the topic as it is. However it might be helpful in the case that a trigger in your topic is very short or has very few words, and you want to make sure that this trigger will have a good chance of matching before anything that appears in a different topic.</p>
<p>You can combine inherited and included topics together, too.</p>

<pre>  &gt; topic abc includes alpha beta delta inherits gamma
    + how are you
    - Good, how are you?
  &lt; topic
  // Matching order:
  how are you
  alpha trigger
  delta trigger
  beta trigger
  *
  gamma trigger
</pre>
<p>In this example, the combined triggers from abc, alpha, beta, and delta are all merged together in one pool and sorted amongst themselves, and then triggers from gamma are placed after them in the sort list.</p>
<p>This effectively means you can combine the triggers from multiple topics together, and have ALL of those triggers override triggers from an inherited topic.</p>
<p>You can use as many &quot;includes&quot; and &quot;inherits&quot; keywords as you want, but the order you specify them has no effect. So the following two formats are identical:</p>

<pre>  &gt; topic alpha includes beta inherits gamma
  &gt; topic alpha inherits gamma includes beta
</pre>
<p>In both cases, alpha and beta's triggers are pooled and have higher priority than gamma's. If gamma wants to include beta and have alpha's triggers be higher priority than gamma's and beta's, gamma will need to include beta first.</p>

<pre>  &gt; topic gamma includes beta
  &gt; topic alpha inherits gamma
</pre>
<p>In this case the triggers in &quot;alpha&quot; are higher priority than the combined triggers in gamma and beta.</p>
<p><i>object</i></p>
<p>Objects are bits of program code that the interpreter should try to process. The programming language that the interpreter was written in will determine whether or not it will attempt to process the object.</p>
<p>See &quot;OBJECT MACROS&quot; for more information on objects.</p>
<p>The &quot;object&quot; label should have two arguments: a lowercase single-word name for the object, and the programming language that the object should be interpreted by, which should also be lowercase.</p>
<p>Example:</p>

<pre>  &gt; object encode perl
    my ($obj,$method,@args) = @_;
    my $msg = join(&quot; &quot;,@args);
    use Digest::MD5 qw(md5_hex);
    use MIME::Base64 qw(encode_base64);
    if ($method eq 'md5') {
      return md5_hex($msg);
    }
    else {
      return encode_base64($msg);
    }
  &lt; object
</pre> <h3>+ TRIGGER</h3>
<p>The &quot;+&quot; command is the basis for all things that actually do stuff within a RiveScript document. The trigger command is what matches the user's message to a response.</p>
<p>The trigger's text should be entirely lowercase and not contain any symbols (except those used for matching complicated messages). That is, a trigger that wants to match &quot;&quot;what's your name&quot;&quot; shouldn't be used; you should use a &quot;sub&quot;stitution to convert &quot;what's&quot; into &quot;what is&quot; ahead of time.</p>
<p>Example:</p>

<pre>  + are you a bot
  - How did you know I'm a robot?
</pre>
<p><i>Atomic Trigger</i></p>
<p>An atomic trigger is a trigger that matches nothing but plain text. It doesn't contain any wildcards (&quot;*&quot;) or optionals, but it may contain alternations. Atomic triggers should take higher priority for matching a client's message than should triggers containing wildcards and optionals.</p>
<p>Examples:</p>

<pre>  + hello bot
  + what is your name
  + what is your (home|office) phone number
  + who is george w bush
</pre>
<p><i>Trigger Wildcards</i></p>
<p>Using an asterisk (&quot;*&quot;) in the trigger will make it act as a wildcard. Anything the user says in place of the wildcard may still match the trigger. For example:</p>

<pre>  + my name is *
  - Pleased to meet you, &lt;star&gt;.
</pre>
<p>An asterisk (&quot;*&quot;) will match any character (numbers and letters). If you want to only match numbers, use &quot;#&quot;, and to match only letters use &quot;_&quot;. Example:</p>

<pre>  // This will ONLY take a number as the wildcard.
  + i am # years old
  - I will remember that you are &lt;star&gt; years old.
  // This will ONLY take letters but not numbers.
  + my name is _
  - Nice to meet you, &lt;star&gt;.
</pre>
<p>The values matched by the wildcards can be retrieved in the responses by using the tags &quot;&lt;star1&gt;&quot;, &quot;&lt;star2&gt;&quot;, &quot;&lt;star3&gt;&quot;, etc. in the order that the wildcard appeared. &quot;&lt;star&gt;&quot; is an alias for &quot;&lt;star1&gt;&quot;.</p>
<p><i>Trigger Alternations</i></p>
<p>An alternation in a trigger is a sub-set of strings, in which any one of the strings will still match the trigger. For example, the following trigger should match both &quot;are you okay&quot; and &quot;are you alright&quot;:</p>

<pre>  + are you (okay|alright)
</pre>
<p>Alternations can contain spaces in them, too.</p>

<pre>  + (are you|you) (okay|alright)
</pre>
<p>That would match all of the following questions from the client:</p>

<pre>  are you okay
  are you alright
  you okay
  you alright
</pre>
<p>Alternations match the same as wildcards do; they can be retrieved via the &quot;&lt;star&gt;&quot; tags.</p>
<p><i>Trigger Optionals</i></p>
<p>Triggers can contain optional words as well. Optionals are written similarly to alternations, but they use square braces. The following example would match both &quot;what is your phone number&quot; as well as &quot;what is your <b>home</b> phone number&quot;</p>

<pre>  + what is your [home] phone number
</pre>
<p>Optionals do <b>NOT</b> match like wildcards do. They do NOT go into the &quot;&lt;star&gt;&quot; tags. The reason for this is that optionals are optional, and won't always match anything if the client didn't actually say the optional word(s).</p>
<p><i>Arrays in Triggers</i></p>
<p>Arrays defined via the &quot;! DEFINITION&quot; &quot;array&quot; commands can be used within a trigger. This is the only place where arrays are used, and they're added as a convenience feature.</p>
<p>For example, you can make an array of color names, and then use that array in multiple triggers, without having to copy a whole bunch of alternation code between triggers.</p>

<pre>  ! array colors = red green blue cyan magenta yellow black white orange brown
  + i am wearing a (@colors) shirt
  - I don't know if I have a shirt that's colored &lt;star&gt;.
  + my favorite color is (@colors)
  - I like &lt;star&gt; too.
  + i have a @colors colored *
  - Have you thought about getting a &lt;star&gt; in a different color?
</pre>
<p>When an array is called within parenthesis, it should be matched into a &quot;&lt;star&gt;&quot; tag. When the parenthesis are absent, however, it should not be matched into a &quot;&lt;star&gt;&quot; tag.</p>
<p><i>Priority Triggers</i></p>
<p>A new feature proposed for RiveScript 2.00 is to add a priority tag to triggers. When the interpreter sorts all the loaded triggers into a search sequence, any triggers that have a priority defined will be sorted with higher priority triggers first.</p>
<p>The idea is to have &quot;important&quot; triggers that should always be matched before a different trigger, which may have been a better match, can be tried. The best example would be for commands. For example:</p>

<pre>  + google *
  - Searching Google... &lt;call&gt;google &lt;star&gt;&lt;/call&gt;
  + * or not
  - Or yes. &lt;@&gt;
</pre>
<p>In that example, if the bot had a Google search function and the user wanted to search for whether or not Perl is a superior programming language to PHP, the user might ask &quot;&quot;google is perl better than php or not&quot;&quot;. However, without priorities in effect, that question would actually match the &quot;&quot;* or not&quot;&quot; trigger, because that trigger has more words than &quot;&quot;google *&quot;&quot; does.</p>
<p>Adding a priority to the &quot;&quot;google *&quot;&quot; trigger would ensure that conflicts like this don't happen, by always sorting the Google search trigger with higher priority than the other.</p>

<pre>  + {weight=100}google *
  - Searching Google... &lt;call&gt;google &lt;star&gt;&lt;/call&gt;
</pre>
<p><b>NOTE:</b> It would NOT be recommended to put a priority tag on every one of your triggers. To the interpreter this might mean extra processing work to sort prioritized triggers by each number group. Only add priorities to triggers that need them.</p> <h3>- RESPONSE</h3>
<p>The &quot;-&quot; tag is used to indicate a response to a matched trigger. A single response to a single trigger is called an &quot;atomic response.&quot; When more than one response is given to a single trigger, the collection of responses become a &quot;random response,&quot; where a response is chosen randomly from the list. Random responses can also use a &quot;{weight}&quot; tag to improve the likelihood of one response being randomly chosen over another.</p>
<p><i>Atomic Response</i></p>
<p>A single response to a single trigger makes an Atomic Response. The bot will respond pretty much the same way each time the trigger is matched.</p>
<p>Examples:</p>

<pre>  + hello bot
  - Hello human.
  + my name is *
  - Nice to meet you, &lt;star&gt;.
  + i have a (@colors) shirt
  - You're not the only one that has a &lt;star&gt; shirt.
</pre>
<p><i>Random Response</i></p>
<p>Multiple responses to a single trigger will be chosen randomly.</p>

<pre>  + hello
  - Hey there!
  - Hello!
  - Hi, how are you?
  + my name is *
  - Nice to meet you, &lt;star&gt;.
  - Hi, &lt;star&gt;, my name is &lt;bot name&gt;.
  - &lt;star&gt;, nice to meet you.
</pre>
<p><i>Weighted Random Response</i></p>
<p>When using random responses, it's possible to give weight to them to change the likelihood that a response will be chosen. In this example, the response of &quot;Hello there&quot; will be much more likely to be chosen than would the response of &quot;Hi&quot;.</p>

<pre>  + hello
  - Hello there!{weight=50}
  - Hi.
</pre>
<p>When the &quot;{weight}&quot; tag isn't used, a default weight of 1 is implied for that response. The &quot;{weight}&quot; should always be a number greater than zero and must be an integer (no decimal point).</p> <h3>% PREVIOUS</h3>
<p>The &quot;%&quot; command is for drawing the user back to finish a short discussion. Its behavior is similar to using topics, but is implied automatically and used for short-term things. It's also less strict than topics are; if the client replies in a way that doesn't match, a normal reply is given anyway. For example:</p>

<pre>  + knock knock
  - Who's there?
  + *
  % who is there
  - &lt;star&gt; who?
  + *
  % * who
  - lol! &lt;star&gt;! That's hilarious!
</pre>
<p>The text of the &quot;%&quot; command looks similar to the text next to the trigger. In essence, they work the same; the only difference is that the &quot;%&quot; command matches the last thing that the <i>bot</i> sent to you.</p>
<p>Here's another example:</p>

<pre>  + i have a dog
  - What color is it?
  + (@colors)
  % what color is it
  - That's an odd color for a dog.
</pre>
<p>In that case, if the client says &quot;I have a dog,&quot; the bot will reply asking what color it is. Now, if I tell it the color in my next message, it will reply back and tell me what an odd color that is. However, if I change the topic instead and say something else to the bot, it will answer my new question anyway. This is in contrast to using topics, where I'd be stuck inside of the topic until the bot resets the topic to &quot;random&quot;.</p>
<p>Similarly to the wildcards in &quot;+ Trigger&quot;, the wildcards matched in the &quot;% Previous&quot; command are put into &quot;&lt;botstar&gt;&quot;. See &quot;TAGS&quot; for more information.</p> <h3>^ CONTINUE</h3>
<p>The &quot;^&quot; command is used to continue the text of a lengthy previous command down to the new line. It can be used to extend any other command. Example:</p>

<pre>  + tell me a poem
  - Little Miss Muffit sat on her tuffet\n
  ^ in a nonchalant sort of way.\n
  ^ With her forcefield around her,\n
  ^ the Spider, the bounder,\n
  ^ Is not in the picture today.
</pre>
<p>Note that when the &quot;^&quot; command continues the previous command, no spaces or line breaks are implied at the joining of the two lines. The &quot;\s&quot; and &quot;\n&quot; tags must be explicitly defined where needed.</p> <h3>@ REDIRECT</h3>
<p>The &quot;@&quot; command is used to redirect an entire response to appear as though the client asked an entirely different question. For example:</p>

<pre>  + my name is *
  - Nice to meet you, &lt;star&gt;.
  + call me *
  @ my name is &lt;star&gt;
</pre>
<p>If the client says &quot;call me John&quot;, the bot will redirect it as though the client actually said &quot;my name is John&quot; and give the response of &quot;Nice to meet you, John.&quot;</p> <h3>* CONDITION</h3>
<p>The &quot;*&quot; command is used with conditionals when replying to a trigger. Put simply, they compare two values, and when the comparison is true the associated response is given. The syntax is as follows:</p>

<pre>  * value symbol value =&gt; response
</pre>
<p>The following inequality symbols may be used:</p>

<pre>  ==  equal to
  eq  equal to (alias)
  !=  not equal to
  ne  not equal to (alias)
  &lt;&gt;  not equal to (alias)
  &lt;   less than
  &lt;=  less than or equal to
  &gt;   greater than
  &gt;=  greater than or equal to
</pre>
<p>In each of the value places, tags can be used to i.e. insert client or bot variables.</p>
<p>Examples:</p>

<pre>  + am i a boy or a girl
  * &lt;get gender&gt; eq male   =&gt; You told me you were a boy.
  * &lt;get gender&gt; eq female =&gt; You told me you were a girl.
  - You never told me what you were.
  + am i your master
  * &lt;id&gt; eq &lt;bot master&gt; =&gt; Yes, you are.
  - No, you're not my master.
  + my name is *
  * &lt;get name&gt; eq &lt;star&gt;    =&gt; I know, you told me that already.
  * &lt;get name&gt; ne undefined =&gt; Did you get a name change?&lt;set name=&lt;star&gt;&gt;
  - &lt;set name=&lt;star&gt;&gt;Nice to meet you, &lt;star&gt;.
</pre>
<p>It's recommended practice to always include at least one response in case all of the conditionals return false.</p>
<p><b>NOTE:</b> Conditionals are tried in the order they appear in the RiveScript document, and the next condition is tried when the previous ones are false.</p> <h3>// COMMENT</h3>
<p>The &quot;//&quot; command is for putting comments into your RiveScript document. The C-style multiline comment syntax &quot;/* */&quot; is also supported.</p>
<p>Comments on their own line should be ignored by all interpreters. For inline comments, only the &quot;//&quot; format is acceptable. If you want a literal &quot;//&quot; in your RiveScript data, escape at least one of the symbols, i.e. &quot;\//&quot; or &quot;\/\/&quot; or &quot;/\/&quot;.</p>
<p>Examples:</p>

<pre>  // A single regular comment
  /*
    This comment can span
    multiple lines
  */
  &gt; begin // The &quot;BEGIN&quot; block
    + request // This is required
    - {ok}    // An {ok} means to get a real reply
  &lt; begin//End the begin block
</pre> <h2>OBJECT MACROS</h2>
<p>An &quot;object macro&quot; is a piece of program code that is processed by the interpreter to give a little more &quot;kick&quot; to the RiveScript. All objects are required to define the programming language they use. Ones that don't should result in vociferous warnings by the interpreter.</p>
<p>Objects should be able to be declared inline within RiveScript code, however they may also be defined by the program utilizing the interpreter as well. All objects should receive, at a minimum, some kind of reference to the RiveScript interpreter object that called them.</p>
<p>Here is an example of a simple Perl object that encodes a bit of text into MD5 or Base64.</p>

<pre>  &gt; object encode perl
    my ($obj,$method,@args) = @_;
    my $msg = join(&quot; &quot;,@args);
    use Digest::MD5 qw(md5_hex);
    use MIME::Base64 qw(encode_base64);
    if ($method eq 'md5') {
      return md5_hex($msg);
    }
    else {
      return encode_base64($msg);
    }
  &lt; object
</pre>
<p>To call an object within a response, call it in the format of:</p>

<pre>  &lt;call&gt;object_name arguments&lt;/call&gt;
</pre>
<p>For example:</p>

<pre>  + encode * in md5
  - The MD5 hash of &quot;&lt;star&gt;&quot; is: &lt;call&gt;encode md5 &lt;star&gt;&lt;/call&gt;
  + encode * in base64
  - The Base64 hash of &quot;&lt;star&gt;&quot; is: &lt;call&gt;encode base64 &lt;star&gt;&lt;/call&gt;
</pre>
<p>In the above examples, &quot;encode&quot; calls on the object named &quot;encode&quot;, which we defined above; &quot;md5&quot; and &quot;base64&quot; calls on the method name, which is received by the object as $method. Finally, @args as received by the object would be the value of &lt;star&gt; in this example.</p>
<p>$obj in this example would be a reference to the RiveScript interpreter.</p> <h2>TAGS</h2>
<p>Tags are bits of text inserted within the argument space of a RiveScript command. As a general rule of thumb, tags with &lt;angle brackets&gt; are for setting and getting a variable or for inserting text. Tags with {curly brackets} modify the text around them, such as to change the formatting of enclosed text.</p>
<p>No tags can be used within &quot;! Definition&quot; and &quot;&gt; Label&quot; under any circumstances.</p>
<p>Unless otherwise specified, all of the tags can be used within every RiveScript command.</p> <h3>&lt;star&gt;, &lt;star1&gt; - &lt;starN&gt;</h3>
<p>The &quot;&lt;star&gt;&quot; tags are used for matching responses. See &quot;+ TRIGGER&quot; for usage examples.</p>
<p>The &quot;&lt;star&gt;&quot; tags can NOT be used within &quot;+ Trigger&quot;.</p> <h3>&lt;botstar&gt;, &lt;botstar1&gt; - &lt;botstarN&gt;</h3>
<p>If the trigger included a &quot;% Previous&quot; command, &quot;&lt;botstar&gt;&quot; will match any wildcards that matched the bot's previous response.</p>

<pre>  + ask me a question
  - What color's your {random}shirt shoes socks{/random}
  + *
  % what colors your *
  - I wouldn't like &lt;star&gt; as a color for my &lt;botstar&gt;.
</pre> <h3>&lt;input1&gt; - &lt;input9&gt;; &lt;reply1&gt; - &lt;reply9&gt;.</h3>
<p>The input and reply tags insert the previous 1 to 9 things the client said, and the last 1 to 9 things the bot said, respectively. When these tags are used with &quot;+ Trigger&quot;, they should be formatted against substitutions first. This way, the bot might be able to detect when the client is repeating themself or when they're repeating the bot's replies.</p>

<pre>  + &lt;reply1&gt;
  - Don't repeat what I say.
  + &lt;input1&gt;
  * &lt;input1&gt; eq &lt;input2&gt; =&gt; That's the second time you've repeated yourself.
  * &lt;input1&gt; eq &lt;input3&gt; =&gt; If you repeat yourself again I'll stop talking to you.
  * &lt;input1&gt; eq &lt;input4&gt; =&gt; That's it. I'm done talking to you.{topic=blocked}
  - Please don't repeat yourself.
</pre>
<p>&quot;&lt;input&gt;&quot; and &quot;&lt;reply&gt;&quot; are aliases for &quot;&lt;input1&gt;&quot; and &quot;&lt;reply1&gt;&quot;, respectively.</p> <h3>&lt;id&gt;</h3>
<p>The &quot;&lt;id&gt;&quot; tag inserts the client's ID, as told to the RiveScript interpreter when the client's ID and message were passed in.</p> <h3>&lt;bot&gt;</h3>
<p>Insert a bot variable, which was previously defined via the &quot;! Definition&quot; &quot;var&quot; commands.</p>

<pre>  + what is your name
  - I am &lt;bot name&gt;, a chatterbot created by &lt;bot company&gt;.
  + my name is &lt;bot name&gt;
  - &lt;set name=&lt;bot name&gt;&gt;What a coincidence, that's my name too!
</pre>
<p>The &quot;&lt;bot&gt;&quot; tag allows assignment as well (which deprecates the old &quot;{!...}&quot; tag.</p>

<pre>  + set mood to (happy|angry|sad)
  * &lt;get master&gt; == true =&gt; &lt;bot mood=&lt;star&gt;&gt;Updated my mood.
  - Only my botmaster can do that.
</pre> <h3>&lt;env&gt;</h3>
<p>Insert a global variable, which was previously defined via &quot;! Definition&quot; &quot;global&quot; commands.</p>

<pre>  + is debug mode enabled
  * &lt;env debug&gt; == 1 =&gt; Yes, debug mode is active.
  - No, debug mode is set to &quot;&lt;env debug&gt;&quot;
</pre>
<p>The &quot;&lt;env&gt;&quot; tag allows assignment as well (which deprecates the old &quot;{!...}&quot; tag).</p>

<pre>  + turn debug mode on
  * &lt;get master&gt; == true =&gt; &lt;env debug=1&gt;Debug mode enabled.
  - You can't turn debug mode on.
</pre> <h3>&lt;get&gt;, &lt;set&gt;</h3>
<p>Get and set a client variable. These variables are local to the user ID that is chatting with the bot.</p>

<pre>  + my name is *
  - &lt;set name=&lt;star&gt;&gt;Nice to meet you, &lt;star&gt;.
</pre>
<p>&lt;get&gt; can be used within &quot;+ Trigger&quot;, but &lt;set&gt; can not.</p> <h3>&lt;add&gt;, &lt;sub&gt;, &lt;mult&gt;, &lt;div&gt;</h3>
<p>Add, subtract, multiply, and divide a numeric client variable, respectively.</p>

<pre>  + give me 5 points
  - &lt;add points=5&gt;I've added 5 points to your account.
</pre>
<p>These tags can not be used within &quot;+ Trigger&quot;.</p> <h3>{topic=...}</h3>
<p>Change the client's topic. This tag can only be used with &quot;* Condition&quot; and &quot;- Response&quot;.</p> <h3>{weight=...}</h3>
<p>When used with &quot;- Response&quot;, this will weigh the response more heavily to be chosen when random responses are available. When used with &quot;+ Trigger&quot;, this sets that trigger to have a higher matching priority.</p> <h3>{@...}, &lt;@&gt;</h3>
<p>Perform an inline redirection. This should work like a regular redirection but is embedded within another response. This tag can only be used with &quot;- Response&quot;, and in the response part of a &quot;* Condition&quot;.</p>
<p>&lt;@&gt; is an alias for {@&lt;star&gt;}</p>

<pre>  + your *
  - I think you meant to say &quot;you are&quot; or &quot;you're&quot;, not &quot;your&quot;. {@you are &lt;star&gt;}
</pre> <h3>{!...}</h3>
<p>Perform an inline definition. This can be used just like the normal &quot;! Definition&quot; command from within a reply. This tag can only be used with &quot;- Response&quot;.</p>
<p><b>This tag is deprecated</b>. This tag's purpose was to redefine a global or bot variable on the fly. Instead, the env and bot tags allow assignment.</p>

<pre>  + set bot mood to *
  - &lt;bot mood=&lt;star&gt;&gt;Bot mood set to &lt;star&gt;.
</pre> <h3>{random}...{/random}</h3>
<p>Insert a sub-set of random text. This tag can NOT be used with &quot;+ Trigger&quot;. Use the same array syntax as when defining arrays (separate single-word groups with spaces and multi-word groups with pipes).</p>

<pre>  + say something random
  - This {random}sentence statement{/random} has a random {random}set of words|gang of vocabulary{/random}.
</pre> <h3>{person}...{/person}, &lt;person&gt;</h3>
<p>Process &quot;person&quot; substitutions on a group of text.</p>

<pre>  + say *
  - Umm... &quot;&lt;person&gt;&quot;
</pre>
<p>In that example, if the client says &quot;say you are a robot&quot;, the bot should reply, &quot;Umm... &quot;I am a robot.&quot;&quot;</p>
<p>&lt;person&gt; is an alias for {person}&lt;star&gt;{/person}.</p> <h3>{formal}...{/formal}, &lt;formal&gt;</h3>
<p>Formalize A String Of Text (Capitalize Every First Letter Of Every Word).</p>

<pre>  + my name is *
  - Nice to meet you, &lt;formal&gt;.
</pre>
<p>&lt;formal&gt; is an alias for {formal}&lt;star&gt;{/formal}.</p> <h3>{sentence}...{/sentence}, &lt;sentence&gt;</h3>
<p>Format a string of text in sentence-case (capitilizing only the first letter of the first word of each sentence).</p>
<p>&lt;sentence&gt; is an alias for {sentence}&lt;star&gt;{/sentence}.</p> <h3>{uppercase}...{/uppercase}, &lt;uppercase&gt;</h3>
<p>FORMAT A STRING OF TEXT INTO UPPERCASE.</p>
<p>&lt;uppercase&gt; is an alias for {uppercase}&lt;star&gt;{/uppercase}.</p> <h3>{lowercase}...{/lowercase}, &lt;lowercase&gt;</h3>
<p>format a string of text into lowercase.</p>
<p>&lt;lowercase&gt; is an alias for {lowercase}&lt;star&gt;{/lowercase}.</p> <h3>{ok}</h3>
<p>This is used only with the &quot;request&quot; trigger within the BEGIN block. It tells the interpreter that it's okay to go and get a real response to the client's message.</p> <h3>\s</h3>
<p>Inserts a white space character. This is useful with the &quot;^ Continue&quot; command.</p> <h3>\n</h3>
<p>Inserts a line break character.</p> <h3>\/</h3>
<p>Inserts a forward slash.</p> <h3>\#</h3>
<p>Inserts a pound symbol.</p> <h2>INTERPRETER IMPLEMENTATION</h2>
<p>Interpreters of RiveScript should follow these guidelines when interpreting RiveScript code. This details some of the priorities for processing tags and sorting internal data structures. This part of the document should be programming-language-independent.</p> <h3>STANDARD GLOBAL VARIABLES</h3>
<p>The interpreter must support the following standard global variables:</p>

<pre>  depth = a recursion limit before an attempt to fetch a reply will be abandoned.
</pre>
<p>It's recommended to also have a &quot;debug&quot; variable for consistency, but it may not be applicable.</p>
<p>The &quot;depth&quot; variable is strongly encouraged, though. It's to set a user-defineable recursion limit when fetching a response. For example, a pair of triggers like this will cause infinite recursion:</p>

<pre>  + one
  @ two
  + two
  @ one
</pre>
<p>The interpreter should protect itself against such possibilities and provide a &quot;depth&quot; variable to allow the user to adjust the recursion limit.</p>

<pre>  ! global depth = 25
</pre> <h3>PARSING GUIDELINES</h3>
<p>Interpreters should parse all of the RiveScript documents ahead of time and store them in an efficient way in which replies can be looked up quickly.</p>
<p><i>Sorting +Triggers</i></p>
<p>Triggers should be sorted in a &quot;most specific first&quot; order. That is:</p>

<pre>  1. Atomic triggers first. Sort them so that the triggers with the most amount
     of words are on top. For multiple triggers with the same amount of words,
     sort them by length, and then alphabetically if there are still matches
     in length.
  2. Sort triggers that contain optionals in their triggers next. Sort them in
     the same manner as the atomic triggers.
  3. Sort triggers containing wildcards next. Sort them by the number of words
     that aren't wildcards. The order of wildcard sorting should be as follows:
     A. Alphabetic wildcards (_)
     B. Numeric wildcards (#)
     C. Global wildcards (*)
  4. The very bottom of the list will be a trigger that simply matches * by
     itself, if it exists. If triggers of only _ or only # exist, sort them in
     the same order as in step 3.
</pre>
<p><i>Sorting </i><i>%Previous</i><i></i></p>
<p>&quot;% Previous&quot; triggers should be sorted in the same manner as &quot;+ Triggers&quot;, and associated with the reply group that they belong to (creating pseudotopics for each &quot;% Previous&quot; is a good way to go).</p>
<p><i>Syntax Checking</i></p>
<p>It will be helpful if the interpreter also offers syntax checking and will give verbose warnings when it tries to parse something that doesn't follow standards. When possible, it should try to correct the error, but should still emit a warning so that the author might fix it.</p>
<p>It would also be good practice to keep track of file names and line numbers of each parsed command, so that syntax warnings can direct the author to the exact location where the problem occurred.</p> <h3>REPLY FETCHING</h3>
<p>When attempting to get a response to a client's message, the interpreter should support the sending of a &quot;sender ID&quot; along with the message. This would preferably be a screen name or handle of the client who is sending the message, and the interpreter should be able to keep different groups of user variables for each user ID. The &lt;id&gt; tag should substitute for the user's ID.</p>
<p>If the BEGIN block was defined in any of the loaded RiveScript documents, it should be tried for the &quot;request&quot; trigger. That is, this trigger should be matched:</p>

<pre>  &gt; begin
    + request
    - {ok}
  &lt; begin
</pre>
<p>The interpreter should make the request for that trigger in the context of the calling user, and allow it to change the user's topic or set a user variable immediately. Do not process any other tags that are present in the response (see &quot;TAG PRIORITY&quot;).</p>
<p>If the response contains the &quot;{ok}&quot; tag, then make a second request to try to match the client's actual message. When a response was found, substitute the &quot;{ok}&quot; tag from the BEGIN response with the text of the actual response the client wanted, and then process any remaining tags in the BEGIN response. Finally, return the reply to the client.</p>
<p>When fetching responses, the following order of events should happen.</p>

<pre>  1. Build in a system of recursion prevention. Since replies can redirect to
     other replies, there's the possibility of deep recursion. The first thing
     that the reply fetching routine should do is prevent this from getting out
     of control.
  2. Dig through the triggers under the client's current topic. Check to see if
     there are any %Previous commands on any of these topics and see if they
     match the bot's last message to the client. If so, make sure the client's
     current message matches the trigger in question. If so, we have a response
     set; skip to step 4.
  3. Find a trigger that matches the client's message. If one is found, we have
     a response set; continue to step 4.
  4. If we found a reply set, process the reply. First check if this reply set
     has a &quot;solid redirection&quot; (an @ command). If so, recurse the response
     routine with the redirection trigger and resume from step 1. Break when an
     eventual response was returned.
  5. Process conditionals if they exist in order. As soon as one of them returns
     true, we have a response and break. If none are true, continue to step 6.
  6. See if there is more than one response to this trigger. If any of the random
     responses has a {weight}, take that into account as a random response is
     chosen. If we have a reply now, break.
  7. If there is still no reply, insert a generic &quot;no reply&quot; error message.
</pre>
<p>When a reply was obtained, then tags should be executed on them in the order defined under &quot;TAG PRIORITY&quot;.</p> <h3>TAG PRIORITY</h3>
<p><i>Within BEGIN/Request</i></p>
<p>Within the &quot;request&quot; response of the BEGIN block, the following tags can be executed prior to getting a real response for the client's message:</p>

<pre>  {topic}
  &lt;set&gt;
</pre>
<p>All other tags, especially modifier tags, must be held off until the final response has been given. Substitute &quot;{ok}&quot; for the final response, and then process the other tags.</p>
<p>Things like this should be able to work:</p>

<pre>  &gt; begin
    + request
    * &lt;get name&gt; eq undefined =&gt; {topic=new_user}{ok}
    * &lt;bot mood&gt; eq happy     =&gt; {ok}
    * &lt;bot mood&gt; eq angry     =&gt; {uppercase}{ok}{/uppercase}
    * &lt;bot mood&gt; eq sad       =&gt; {lowercase}{ok}{/lowercase}
    - {ok}
  &lt; begin
</pre>
<p><i>Within +Trigger</i></p>
<p>All tags that appear within the context of &quot;+ Trigger&quot; must be processed prior to any attempts to match on the trigger.</p>
<p><i>Within Replies</i></p>
<p>The order that the tags should be processed within a response or anywhere else that a tag is allowed is as follows:</p>

<pre>  &lt;star&gt;      # Static text macros
  &lt;input&gt;     #
  &lt;reply&gt;     #
  &lt;id&gt;        #
  \s          #
  \n          #
  \\          #
  \#          #
  {random}    # Random text insertion (which may contain other tags)
  &lt;person&gt;    # String modifiers
  &lt;formal&gt;    #
  &lt;sentence&gt;  #
  &lt;uppercase&gt; #
  &lt;lowercase&gt; #
  &lt;bot&gt;*      # Insert bot variables
  &lt;env&gt;*      # Insert environment variables
  &lt;set&gt;*      # User variable modifiers
  &lt;add&gt;*      #
  &lt;sub&gt;*      #
  &lt;mult&gt;*     #
  &lt;div&gt;*      #
  &lt;get&gt;*      # Get user variables
  {topic}     # Set user topic
  &lt;@&gt;         # Inline redirection
  &lt;call&gt;      # Object macros.
</pre>
<p>* The variable manipulation tags should all be processed &quot;at the same time&quot;, not in any particular order. This will allow, for example, the following sort of trigger to work:</p>

<pre>  + my name is *
  * &lt;get name&gt; != undefined =&gt;
    ^ &lt;set oldname=&lt;get name&gt;&gt;I thought your name was &lt;get oldname&gt;?
    ^ &lt;set name=&lt;formal&gt;&gt;
  - &lt;set name=&lt;formal&gt;&gt;Nice to meet you.
</pre>
<p>In older implementations of RiveScript, `set` tags were processed earlier than `get` making it impossible to copy variables. Implementations should process this group of tags from the most-embedded outward.</p>
<p>An easy way to do this is with a regular expression that matches a tag that contains no other tag, and make multiple passes until no tags remain that match the regexp:</p>

<pre>  /&lt;([^&lt;]+?)&gt;/
</pre> <h2>REVERSE COMPATIBILITY</h2>
<p>RiveScript 2.00 will have limited backwards compatibility with RiveScript 1.x documents. Here is a full breakdown of the differences:</p>

<pre>  RiveScript Changes from 1.02 to 2.00
  ------------------------------------
  REMOVED:
  - Variants of !DEFINITION
    - ! addpath
    - ! include
    - ! syslib
  - RiveScript Libraries (RSL files)
  - RiveScript Packages  (RSP files)
    - These made code management messy. Keep your own
      brain's files together!
  COMPATIBLE CHANGES:
  - Object macros now require the programming language to be defined.
    - Old way: &gt; object encode
    - New way: &gt; object encode perl
  - The ^CONTINUE command can extend every command.
  - Most tags can be used with almost every command.
  - Topics can inherit triggers from other topics now.
  INCOMPATIBLE CHANGES:
  - Conditionals work differently now. Instead of comparing variables to values,
    they compare values to values, and each value can &lt;get&gt; variables to compare.
    - Old way: * name       =  Bob =&gt; Hello Bob!
    - New way: * &lt;get name&gt; eq Bob =&gt; Hello Bob!
  - Conditionals no longer use a single = for &quot;equal to&quot; comparison. Replace it
    with either == or &quot;eq&quot;.
  - Object macros will receive a reference to the RiveScript object as their first
    argument.
  - Objects are called in a new &lt;call&gt; syntax instead of the old &amp;object one.
  NEW THINGS:
  - {weight} is a valid tag in triggers now to increase matching priority.
  - &lt;env&gt; has been added for calling global variables.
  - &lt;botstar&gt; has been added for wildcard matching on %previous.
  - Conditionals have more inequality comparisons now:
    &quot;==&quot; and &quot;eq&quot;        : equal to
    &quot;!=&quot;, &quot;ne&quot;, and &quot;&lt;&gt;&quot; : not equal to
</pre>
<p>Nice interpreters might be able to fix some old RiveScript code to make them work. For example, if a condition is found that has one equals sign instead of two, it could print a warning that it's detected RiveScript 1.x code in action and automatically adjust it to 2.x standards, and perhaps reparse the entire file or group of files, assuming that they are RiveScript 1.x code and fix these inconsistencies altogether.</p>
<p>Or perhaps there will just be a converter tool created that would go through code that it already assumes will be RiveScript 1.x and update it to 2.x standards.</p> <h2>REVISIONS</h2>
<pre>  Rev 12 - Nov 30, 2014
  - Added implementation guidelines for dealing with variable-setting tags.
  Rev 11 - Jun 13, 2013
  - Clarify the ability for the &lt;bot&gt; and &lt;env&gt; tags to be used for assignment.
  Rev 10 - May 15, 2012
  - Deprecated the {!...} tag. It was intended for reassigning global or bot
    variables. Instead use &lt;env name=value&gt;, &lt;bot name=value&gt;.
  Rev 9 - Jul 31, 2009
  - Added more explicit details on the usage of the BEGIN block, under the
    section on &gt;Labels / &quot;begin&quot;
  - Revised the WD, fixing some typos.
  Rev 8 - Jul 30, 2009
  - The proper format for the `! version` line is to be `! version = 2.00`,
    and not `! version 2.00`
  - Included the &quot;includes&quot; option for triggers and changed how &quot;inherits&quot;
    works.
  Rev 7 - Dec  4, 2008
  - Topics are able to inherit additional triggers that belong to different
    topics, in the &quot;&gt; topic alpha inherits beta&quot; syntax.
  - Added more documentation to the &quot;! array&quot; section of the document. Also
    check that section for some changes to the way arrays should be processed by
    the interpreter.
  - Deprecated the # command for inline comments. Use only // and /* */.
  Rev 6 - Sep 15, 2008
  - Updated the section about # for inline comments: when used next to a
    +Trigger, there should be at least 2 spaces before the # symbol and 1 space
    after, to avoid confusion with # as a wildcard character.
  Rev 5 - Jul 22, 2008
  - Added two new variants of the wildcard: # will match only numbers and _ will
    match only letters. * will still match anything at all.
  Rev 4 - Jun 19, 2008
  - Rearranged tag priorities:
    - &lt;bot&gt; and &lt;env&gt; moved higher up.
  Rev 3 - Apr  2, 2008
  - Typo fix: under the !person section, the examples were using !sub
  - Inconsistency fix: under %Previous it was saying the wildcards were
    unmatchable, but this isn't the case (they go into &lt;botstar&gt;).
  - Typo fix: under OBJECT MACROS, fixed the explanation of the code to match
    the new object syntax.
  - Inconsistency fix: &lt;@&gt; can be used in the response portion of conditionals.
  - Rearranged the tag priorities:
    - String modifiers (person - lowercase) come in higher priority than
      {random}
    - &lt;env&gt; comes in after &lt;bot&gt;
  - Typo fix: updated the object syntax (&lt;call&gt;) in the priority list.
  Rev 2 - Feb 18, 2008
  - Moved {random} to higher tag priority.
  - Change the &amp;object syntax to &lt;call&gt;
  - Added the &lt;env&gt; variable.
  - Added the &lt;botstar&gt; variable.
  Rev 1 - Jan 15, 2008
  - Added the {priority} tag to triggers, to increase a trigger's matching
    priority over others, even when another trigger might be a better match
    to the client's message.
</pre> <h2>DISCLAIMER</h2>
<p>Note that this document is only a working draft of the RiveScript 2.00 specification and may undergo numerous changes before a final standard is agreed on. Changes to this document after the creation date on January 14, 2008 will be noted in a change log.</p>
<p>http://www.rivescript.com/</p>
