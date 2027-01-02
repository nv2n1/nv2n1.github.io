---
title: "mdbTutorialIM(5)"
name: "mdbtutorialim"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mdbtutorialim/"
description: "mdbTutorialIM – Tutorial of input method"
---

<p>mdbTutorialIM – Tutorial of input method</p>
 <h2>Structure of an input method file</h2>
<p>An input method is defined in a *.mim file with this format.</p>

<pre>(input-method LANG NAME)
(description (_ &quot;DESCRIPTION&quot;))
(title &quot;TITLE-STRING&quot;)
(map
  (MAP-NAME
    (KEYSEQ MAP-ACTION MAP-ACTION ...)        &lt;- rule
    (KEYSEQ MAP-ACTION MAP-ACTION ...)        &lt;- rule
    ...)
  (MAP-NAME
    (KEYSEQ MAP-ACTION MAP-ACTION ...)        &lt;- rule
    (KEYSEQ MAP-ACTION MAP-ACTION ...)        &lt;- rule
    ...)
  ...)
(state
  (STATE-NAME
    (MAP-NAME BRANCH-ACTION BRANCH-ACTION ...)   &lt;- branch
    ...)
  (STATE-NAME
    (MAP-NAME BRANCH-ACTION BRANCH-ACTION ...)   &lt;- branch
    ...)
  ...)</pre>
<p>Lowercase letters and parentheses are literals, so they must be written as they are. Uppercase letters represent arbitrary strings.</p>
<p>KEYSEQ specifies a sequence of keys in this format:</p>

<pre>  (SYMBOLIC-KEY SYMBOLIC-KEY ...)
</pre>
<p>where SYMBOLIC-KEY is the keysym value returned by the xev command. For instance</p>

<pre>  (n i)
</pre>
<p>represents a key sequence of &lt;n&gt; and &lt;i&gt;. If all SYMBOLIC-KEYs are ASCII characters, you can use the short form</p>

<pre>  &quot;ni&quot;
</pre>
<p>instead. Consult <b>Input Method</b> for Non-ASCII characters.</p>
<p>Both MAP-ACTION and BRANCH-ACTION are a sequence of actions of this format:</p>

<pre>  (ACTION ARG ARG ...)
</pre>
<p>The most common action is insert<b>, which is written as this:</b></p>

<pre>  (insert &quot;TEXT&quot;)
</pre>
<p>But as it is very frequently used, you can use the short form</p>

<pre>  &quot;TEXT&quot;
</pre>
<p>If 'TEXT'<b> contains only one character 'C', you can write it as</b></p>

<pre>  (insert ?C)
</pre>
<p>or even shorter as</p>

<pre>  ?C
</pre>
<p>So the shortest notation for an action of inserting 'a' is</p>

<pre>  ?a
</pre> <h2>Simple example of capslock</h2>
<p>Here is a simple example of an input method that works as CapsLock.</p>

<pre>(input-method en capslock)
(description (_ &quot;Upcase all lowercase letters&quot;))
(title &quot;a-&gt;A&quot;)
(map
  (toupper (&quot;a&quot; &quot;A&quot;) (&quot;b&quot; &quot;B&quot;) (&quot;c&quot; &quot;C&quot;) (&quot;d&quot; &quot;D&quot;) (&quot;e&quot; &quot;E&quot;)
           (&quot;f&quot; &quot;F&quot;) (&quot;g&quot; &quot;G&quot;) (&quot;h&quot; &quot;H&quot;) (&quot;i&quot; &quot;I&quot;) (&quot;j&quot; &quot;J&quot;)
           (&quot;k&quot; &quot;K&quot;) (&quot;l&quot; &quot;L&quot;) (&quot;m&quot; &quot;M&quot;) (&quot;n&quot; &quot;N&quot;) (&quot;o&quot; &quot;O&quot;)
           (&quot;p&quot; &quot;P&quot;) (&quot;q&quot; &quot;Q&quot;) (&quot;r&quot; &quot;R&quot;) (&quot;s&quot; &quot;S&quot;) (&quot;t&quot; &quot;T&quot;)
           (&quot;u&quot; &quot;U&quot;) (&quot;v&quot; &quot;V&quot;) (&quot;w&quot; &quot;W&quot;) (&quot;x&quot; &quot;X&quot;) (&quot;y&quot; &quot;Y&quot;)
           (&quot;z&quot; &quot;Z&quot;)))
(state
  (init (toupper)))</pre>
<p>When this input method is activated, it is in the initial condition of the first state (in this case, the only state init<b>). In the initial condition, no key is being processed and no action is suspended. When the input method receives a key event &lt;a&gt;, it searches branches in the current state for a rule that matches &lt;a&gt; and finds one in the map toupper</b>. Then it executes MAP-ACTIONs (in this case, just inserting 'A' in the preedit buffer). After all MAP-ACTIONs have been executed, the input method shifts to the initial condition of the current state.</p>
<p>The shift to <i>the initial condition of the first state</i> has a special meaning; it commits all characters in the preedit buffer then clears the preedit buffer.</p>
<p>As a result, 'A' is given to the application program.</p>
<p>When a key event does not match with any rule in the current state, that event is unhandled and given back to the application program.</p>
<p>Turkish users may want to extend the above example for 'İ' (U+0130: LATIN CAPITAL LETTER I WITH DOT ABOVE). It seems that assigning the key sequence &lt;i&gt; &lt;i&gt; for that character is convenient. So, he will add this rule in toupper<i>.</i></p>

<pre>    (&quot;ii&quot; &quot;İ&quot;)</pre>
<p>However, we already have the following rule:</p>

<pre>    (&quot;i&quot; &quot;I&quot;)</pre>
<p>What will happen when a key event &lt;i&gt; is sent to the input method?</p>
<p>No problem. When the input method receives &lt;i&gt;, it inserts 'I' in the preedit buffer. It knows that there is another rule that may match the additional key event &lt;i&gt;. So, after inserting 'I', it suspends the normal behavior of shifting to the initial condition, and waits for another key. Thus, the user sees 'I' with underline, which indicates it is not yet committed.</p>
<p>When the input method receives the next &lt;i&gt;, it cancels the effects done by the rule for the previous 'i' (in this case, the preedit buffer is cleared), and executes MAP-ACTIONs of the rule for 'ii'. So, 'İ' is inserted in the preedit buffer. This time, as there are no other rules that match with an additional key, it shifts to the initial condition of the current state, which leads to commit 'İ'.</p>
<p>Then, what will happen when the next key event is &lt;a&gt; instead of &lt;i&gt;?</p>
<p>No problem, either.</p>
<p>The input method knows that there are no rules that match the &lt;i&gt; &lt;a&gt; key sequence. So, when it receives the next &lt;a&gt;, it executes the suspended behavior (i.e. shifting to the initial condition), which leads to commit 'I'. Then the input method tries to handle &lt;a&gt; in the current state, which leads to commit 'A'.</p>
<p>So far, we have explained MAP-ACTION, but not BRANCH-ACTION. The format of BRANCH-ACTION is the same as that of MAP-ACTION. It is executed only after a matching rule has been determined and the corresponding MAP-ACTIONs have been executed. A typical use of BRANCH-ACTION is to shift to a different state.</p>
<p>To see this effect, let us modify the current input method to upcase only word-initial letters (i.e. to capitalize). For that purpose, we modify the 'init' state as this:</p>

<pre>  (init
    (toupper (shift non-upcase)))</pre>
<p>Here (shift non-upcase)<i> is an action to shift to the new state non-upcase</i>, which has two branches as below:</p>

<pre>  (non-upcase
    (lower)
    (nil (shift init)))</pre>
<p>The first branch is simple. We can define the new map lower<i> as the following to insert lowercase letters as they are.</i></p>

<pre>(map
  ...
  (lower (&quot;a&quot; &quot;a&quot;) (&quot;b&quot; &quot;b&quot;) (&quot;c&quot; &quot;c&quot;) (&quot;d&quot; &quot;d&quot;) (&quot;e&quot; &quot;e&quot;)
         (&quot;f&quot; &quot;f&quot;) (&quot;g&quot; &quot;g&quot;) (&quot;h&quot; &quot;h&quot;) (&quot;i&quot; &quot;i&quot;) (&quot;j&quot; &quot;j&quot;)
         (&quot;k&quot; &quot;k&quot;) (&quot;l&quot; &quot;l&quot;) (&quot;m&quot; &quot;m&quot;) (&quot;n&quot; &quot;n&quot;) (&quot;o&quot; &quot;o&quot;)
         (&quot;p&quot; &quot;p&quot;) (&quot;q&quot; &quot;q&quot;) (&quot;r&quot; &quot;r&quot;) (&quot;s&quot; &quot;s&quot;) (&quot;t&quot; &quot;t&quot;)
         (&quot;u&quot; &quot;u&quot;) (&quot;v&quot; &quot;v&quot;) (&quot;w&quot; &quot;w&quot;) (&quot;x&quot; &quot;x&quot;) (&quot;y&quot; &quot;y&quot;)
         (&quot;z&quot; &quot;z&quot;)))</pre>
<p>The second branch has a special meaning. The map name nil<i> means that it matches with any key event that does not match any rules in the other maps in the current state. In addition, it does not consume any key event. We will show the full code of the new input method before explaining how it works.</i></p>

<pre>(input-method en titlecase)
(description (_ &quot;Titlecase letters&quot;))
(title &quot;abc-&gt;Abc&quot;)
(map
  (toupper (&quot;a&quot; &quot;A&quot;) (&quot;b&quot; &quot;B&quot;) (&quot;c&quot; &quot;C&quot;) (&quot;d&quot; &quot;D&quot;) (&quot;e&quot; &quot;E&quot;)
           (&quot;f&quot; &quot;F&quot;) (&quot;g&quot; &quot;G&quot;) (&quot;h&quot; &quot;H&quot;) (&quot;i&quot; &quot;I&quot;) (&quot;j&quot; &quot;J&quot;)
           (&quot;k&quot; &quot;K&quot;) (&quot;l&quot; &quot;L&quot;) (&quot;m&quot; &quot;M&quot;) (&quot;n&quot; &quot;N&quot;) (&quot;o&quot; &quot;O&quot;)
           (&quot;p&quot; &quot;P&quot;) (&quot;q&quot; &quot;Q&quot;) (&quot;r&quot; &quot;R&quot;) (&quot;s&quot; &quot;S&quot;) (&quot;t&quot; &quot;T&quot;)
           (&quot;u&quot; &quot;U&quot;) (&quot;v&quot; &quot;V&quot;) (&quot;w&quot; &quot;W&quot;) (&quot;x&quot; &quot;X&quot;) (&quot;y&quot; &quot;Y&quot;)
           (&quot;z&quot; &quot;Z&quot;) (&quot;ii&quot; &quot;İ&quot;))
  (lower (&quot;a&quot; &quot;a&quot;) (&quot;b&quot; &quot;b&quot;) (&quot;c&quot; &quot;c&quot;) (&quot;d&quot; &quot;d&quot;) (&quot;e&quot; &quot;e&quot;)
         (&quot;f&quot; &quot;f&quot;) (&quot;g&quot; &quot;g&quot;) (&quot;h&quot; &quot;h&quot;) (&quot;i&quot; &quot;i&quot;) (&quot;j&quot; &quot;j&quot;)
         (&quot;k&quot; &quot;k&quot;) (&quot;l&quot; &quot;l&quot;) (&quot;m&quot; &quot;m&quot;) (&quot;n&quot; &quot;n&quot;) (&quot;o&quot; &quot;o&quot;)
         (&quot;p&quot; &quot;p&quot;) (&quot;q&quot; &quot;q&quot;) (&quot;r&quot; &quot;r&quot;) (&quot;s&quot; &quot;s&quot;) (&quot;t&quot; &quot;t&quot;)
         (&quot;u&quot; &quot;u&quot;) (&quot;v&quot; &quot;v&quot;) (&quot;w&quot; &quot;w&quot;) (&quot;x&quot; &quot;x&quot;) (&quot;y&quot; &quot;y&quot;)
         (&quot;z&quot; &quot;z&quot;)))
(state
  (init
    (toupper (shift non-upcase)))
  (non-upcase
    (lower (commit))
    (nil (shift init))))</pre>
<p>Let's see what happens when the user types the key sequence &lt;a&gt; &lt;b&gt; &lt; &gt;. Upon &lt;a&gt;, 'A' is inserted into the buffer and the state shifts to non-upcase<i>. So, the next &lt;b&gt; is handled in the non-upcase</i> state. As it matches a rule in the map lower<i>, 'b' is inserted in the preedit buffer and characters in the buffer ('Ab') are committed explicitly by the 'commit' command in BRANCH-ACTION. After that, the input method is still in the non-upcase</i> state. So the next &lt; &gt; is also handled in non-upcase<i>. For this time, no rule in this state matches it. Thus the branch (nil (shift init))</i> is selected and the state is shifted to init<i>. Please note that &lt; &gt; is not yet handled because the map nil</i> does not consume any key event. So, the input method tries to handle it in the init<i> state. Again no rule matches it. Therefore, that event is given back to the application program, which usually inserts a space for that.</i></p>
<p>When you type 'a quick blown fox' with this input method, you get 'A Quick Blown Fox'. OK, you find a typo in 'blown', which should be 'brown'. To correct it, you probably move the cursor after 'l' and type &lt;Backspace&gt; and &lt;r&gt;. However, if the current input method is still active, a capital 'R' is inserted. It is not a sophisticated behavior.</p> <h2>Example of utilizing surrounding text support</h2>
<p>To make the input method work well also in such a case, we must use 'surrounding text support'. It is a way to check characters around the inputting spot and delete them if necessary. Note that this facility is available only with Gtk+ applications and Qt applications. You cannot use it with applications that use XIM to communicate with an input method.</p>
<p>Before explaining how to utilize 'surrounding text support', you must understand how to use variables, arithmetic comparisons, and conditional actions.</p>
<p>At first, any symbol (except for several preserved ones) used as ARG of an action is treated as a variable. For instance, the commands</p>

<pre>  (set X 32) (insert X)</pre>
<p>set the variable X<i> to integer value 32, then insert a character whose Unicode character code is 32 (i.e. SPACE).</i></p>
<p>The second argument of the set<i> action can be an expression of this form:</i></p>

<pre>  (OPERATOR ARG1 [ARG2])</pre>
<p>Both ARG1 and ARG2 can be an expression. So,</p>

<pre>  (set X (+ (* Y 32) Z))</pre>
<p>sets X<i> to the value of Y * 32 + Z</i>.</p>
<p>We have the following arithmetic/bitwise OPERATORs (require two arguments):</p>

<pre>  + - * / &amp; |</pre>
<p>these relational OPERATORs (require two arguments):</p>

<pre>  == &lt;= &gt;= &lt; &gt;</pre>
<p>and this logical OPERATOR (requires one argument):</p>

<pre>  !</pre>
<p>For surrounding text support, we have these preserved variables:</p>

<pre>  @-0, @-N, @+N (N is a positive integer)</pre>
<p>The values of them are predefined as below and can not be altered.</p>

<dl> 
<dt>•</dt> 
<dd>-0<i></i></dd>
</dl>
<p>-1 if surrounding text is supported, -2 if not.</p>
<dl> 
<dt>•</dt> 
<dd>-N<i></i></dd>
</dl>
<p>The Nth previous character in the preedit buffer. If there are only M (M&lt;N) previous characters in it, the value is the (N-M)th previous character from the inputting spot.</p>
<dl> 
<dt>•</dt> 
<dd>+N<i></i></dd>
</dl>
<p>The Nth following character in the preedit buffer. If there are only M (M&lt;N) following characters in it, the value is the (N-M)th following character from the inputting spot.</p>
<p>So, provided that you have this context:</p>

<pre>  ABC|def|GHI</pre>
<p>('def' is in the preedit buffer, two '|'s indicate borders between the preedit buffer and the surrounding text) and your current position in the preedit buffer is between 'd' and 'e', you get these values:</p>

<pre>  @-3 -- ?B
  @-2 -- ?C
  @-1 -- ?d
  @+1 -- ?e
  @+2 -- ?f
  @+3 -- ?G</pre>
<p>Next, you have to understand the conditional action of this form:</p>

<pre>  (cond
    (EXPR1 ACTION ACTION ...)
    (EXPR2 ACTION ACTION ...)
    ...)</pre>
<p>where EXPRn are expressions. When an input method executes this action, it resolves the values of EXPRn one by one from the first branch. If the value of EXPRn is resolved into nonzero, the corresponding actions are executed.</p>
<p>Now you are ready to write a new version of the input method 'Titlecase'.</p>

<pre>(input-method en titlecase2)
(description (_ &quot;Titlecase letters&quot;))
(title &quot;abc-&gt;Abc&quot;)
(map
  (toupper (&quot;a&quot; &quot;A&quot;) (&quot;b&quot; &quot;B&quot;) (&quot;c&quot; &quot;C&quot;) (&quot;d&quot; &quot;D&quot;) (&quot;e&quot; &quot;E&quot;)
           (&quot;f&quot; &quot;F&quot;) (&quot;g&quot; &quot;G&quot;) (&quot;h&quot; &quot;H&quot;) (&quot;i&quot; &quot;I&quot;) (&quot;j&quot; &quot;J&quot;)
           (&quot;k&quot; &quot;K&quot;) (&quot;l&quot; &quot;L&quot;) (&quot;m&quot; &quot;M&quot;) (&quot;n&quot; &quot;N&quot;) (&quot;o&quot; &quot;O&quot;)
           (&quot;p&quot; &quot;P&quot;) (&quot;q&quot; &quot;Q&quot;) (&quot;r&quot; &quot;R&quot;) (&quot;s&quot; &quot;S&quot;) (&quot;t&quot; &quot;T&quot;)
           (&quot;u&quot; &quot;U&quot;) (&quot;v&quot; &quot;V&quot;) (&quot;w&quot; &quot;W&quot;) (&quot;x&quot; &quot;X&quot;) (&quot;y&quot; &quot;Y&quot;)
           (&quot;z&quot; &quot;Z&quot;) (&quot;ii&quot; &quot;İ&quot;)))
(state
  (init
    (toupper
     ;; Now we have exactly one uppercase character in the preedit
     ;; buffer.  So, &quot;@-2&quot; is the character just before the inputting
     ;; spot.
     (cond ((| (&amp; (&gt;= @-2 ?A) (&lt;= @-2 ?Z))
               (&amp; (&gt;= @-2 ?a) (&lt;= @-2 ?z))
               (= @-2 ?İ))
        ;; If the character before the inputting spot is A..Z,
        ;; a..z, or İ, remember the only character in the preedit
        ;; buffer in the variable X and delete it.
        (set X @-1) (delete @-)
        ;; Then insert the lowercase version of X.
        (cond ((= X ?İ) &quot;i&quot;) 
                  (1 (set X (+ X 32)) (insert X))))))))</pre>
<p>The above example contains the new action delete<i>. So, it is time to explain more about the preedit buffer. The preedit buffer is a temporary place to store a sequence of characters. In this buffer, the input method keeps a position called the 'current position'. The current position exists between two characters, at the beginning of the buffer, or at the end of the buffer. The insert</i> action inserts characters before the current position. For instance, when your preedit buffer contains 'ab.c' ('.' indicates the current position),</p>

<pre>  (insert &quot;xyz&quot;)</pre>
<p>changes the buffer to 'abxyz.c'.</p>
<p>There are several predefined variables that represent a specific position in the preedit buffer. They are:</p>

<dl> 
<dt>•</dt> 
<dd>@&lt;, @=, @&gt;<i></i></dd>
</dl>
<p>The first, current, and last positions.</p>
<dl> 
<dt>•</dt> 
<dd>@-, @+<i></i></dd>
</dl>
<p>The previous and the next positions.</p>
<p>The format of the delete<i> action is this:</i></p>

<pre>  (delete POS)</pre>
<p>where POS is a predefined positional variable. The above action deletes the characters between POS and the current position. So, (delete -)<i> deletes one character before the current position. The other examples of delete</i> include the followings:</p>

<pre>  (delete @+)  ; delete the next character
  (delete @&lt;)  ; delete all the preceding characters in the buffer
  (delete @&gt;)  ; delete all the following characters in the buffer</pre>
<p>You can change the current position using the move<i> action as below:</i></p>

<pre>  (move @-)  ; move the current position to the position before the
               previous character
  (move @&lt;)  ; move to the first position</pre>
<p>Other positional variables work similarly.</p>
<p>Let's see how our new example works. Whatever a key event is, the input method is in its only state, init<i>. Since an event of a lower letter key is firstly handled by MAP-ACTIONs, every key is changed into the corresponding uppercase and put into the preedit buffer. Now this character can be accessed with -1</i>.</p>
<p>How can we tell whether the new character should be a lowercase or an uppercase? We can do so by checking the character before it, i.e. -2<i>. BRANCH-ACTIONs in the init</i> state do the job.</p>
<p>It first checks if the character -2<i> is between A to Z, between a to z, or İ by the conditional below.</i></p>

<pre>     (cond ((| (&amp; (&gt;= @-2 ?A) (&lt;= @-2 ?Z))
               (&amp; (&gt;= @-2 ?a) (&lt;= @-2 ?z))
               (= @-2 ?İ))</pre>
<p>If not, there is nothing to do specially. If so, our new key should be changed back into lowercase. Since the uppercase character is already in the preedit buffer, we retrieve and remember it in the variable X<i> by</i></p>

<pre>    (set X @-1)</pre>
<p>and then delete that character by</p>

<pre>    (delete @-)</pre>
<p>Lastly we re-insert the character in its lowercase form. The problem here is that 'İ' must be changed into 'i', so we need another conditional. The first branch</p>

<pre>    ((= X ?İ) &quot;i&quot;)</pre>
<p>means that 'if the character remembered in X is 'İ', 'i' is inserted'.</p>
<p>The second branch</p>

<pre>    (1 (set X (+ X 32)) (insert X))</pre>
<p>starts with '1', which is always resolved into nonzero, so this branch is a catchall. Actions in this branch increase X<i> by 32, then insert X</i>. In other words, they change A...Z into a...z respectively and insert the resulting lowercase character into the preedit buffer. As the input method reaches the end of the BRANCH-ACTIONs, the character is committed.</p>
<p>This new input method always checks the character before the current position, so 'A Quick Blown Fox' will be successfully fixed to 'A Quick Brown Fox' by the key sequence &lt;BackSpace&gt; &lt;r&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
