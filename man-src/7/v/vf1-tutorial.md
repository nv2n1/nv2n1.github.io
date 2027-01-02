---
title: "vf1-tutorial(7)"
name: "vf1-tutorial"
section: "7"
letter: "v"
url: "/docs/linux/man/7-vf1-tutorial/"
description: "vf1-tutorial – a tutorial for the vf1(1) command line gopher client"
---

<p><code>vf1-tutorial</code> – a tutorial for the vf1(1) command line gopher client</p> <h2>INTRODUCTION</h2>
<p>vf1(1) is built around an interactive command prompt. A comprehensive list of the available commands can be found in the vf1(1) man page. This tutorial will introduce some of the most important commands in an informal, step-by-step manner. The tutorial will <i>not</i> cover every detail of using VF-1, but it will cover the basics and get you exploring gopherspace relatively quickly, as well as provide a few tips for experienced users. Read the proper man page if you aspire to wizard status! Since vf1(1) is entirely command-driven, you can safely unplug your mouse the entire time you are using it. :)</p> <h2>BASIC NAVIGATION</h2>
<p>Start up VF-1 by issuing the</p>

<p><code>vf1</code></p>
<p>command to your shell. After a brief welcome message you should see the following command prompt:</p>

<p><code>VF-1&gt;</code></p>
<p>Let's start off by heading to SDF to check out some nice phlogs! You can use the <code>go</code> command to visit a location in gopherspace via its URL:</p>

<p><code>VF-1&gt; go sdf.org</code></p>
<p>If you are lazy, you can type ‘<code>g sdf.org</code>’ instead, i.e. you can abbreviate <code>go</code> to <code>g</code>. Most VF-1 commands can be abbreviated to just one or two characters like this.</p>
<p>After your <code>go</code> command you should see the root menu of the SDF Gopherspace. The different menu items are indicated by numeric indices shown in square brackets. The SDF Member PHLOGOSPHERE should be option [1], so go ahead and type <code>1</code> at the prompt and then enter:</p>

<p><code>VF-1&gt; 1</code></p>
<p>You should see a long list of phlogs fly by, and unless you have a very large screen some menu items will have run off the top of the screen. This will not be an uncommon problem, and there are various ways to deal with it. Obviously, you can scroll up in your terminal like always, but VF-1 gives you other ways to deal with this. One option is to use the</p>

<p><code>VF-1&gt; less</code></p>
<p>command ( <code>less</code> can be abbreviated to <code>l</code> ). This will use the <a href="/docs/linux/man/1-less/">less</a>(1) pager to let you scroll around the menu. You quit less, as always, with q.</p>
<p>If you're only interested in the items at the top of the menu, it can be quicker to just press Enter (i.e. execute an empty line). When you do this VF-1 will print the first 10 items in the menu. Any explanatory text or ASCII art from the menu (i.e. anything achieved with the i item type) will not be printed when you do this. Each time you press Enter you will see the next ten items in the listing. Page through a few times to get a feel for it. This is the fastest way to explore menus, so it's a good habit to pick up.</p>
<p>If you just want to see which phlogs have been updated lately, seeing the first 10 or 20 menu items is probably enough for you. But suppose you are really curious about one phlog in particular. Say you want to know what Tomasino has been up to. You could search for his phlog specifically:</p>

<p><code>VF-1&gt; filter tom</code></p>
<p>If you are lazy, you can use <code>/</code> instead of <code>filter</code>, i.e. <code>/tom</code>.</p>
<p>This will show you the phlogs with “tom” in them (it's a simple case-insensitive search through item names). Tomasino will probably be [1] or [2], so go ahead and type the corresponding index and hit enter to visit Tomasino's gopherhole. Then you can type <code>2</code> and enter to go to his phlog, and then <code>1</code> and enter to read his most recent entry.</p>
<p>Suppose now you want to go back to the main SDF phlog listing. Let's check out your history:</p>

<p><code>VF-1&gt; history</code></p>
<p>If you are lazy, you can abbreviate <code>history</code> to <code>hist</code>, and in fact if you are very lazy you can just use <code>h</code>.</p>
<p>You should this time see a menu of the few places you've been so far, something like the following:</p>

<p><code>[1] gopher://sdf.org:70/1/</code></p>
<p><code>[2] SDF PHLOGOSPHERE (453 phlogs)/ (gopher://gopher.club:70/1/phlogs/)</code></p>
<p><code>[3] [24-Jun-2020] tomasino Tomasino's Gopher Hole/ (gopher://gopher.club:70/1/users/tomasino/)</code></p>
<p><code>[4] Phlog/ (gopher://sdf.org:70/1/users/tomasino/phlog)</code></p>
<p><code>[5] 2020-06-12 - What is Gemini?/ (gopher://gopher.black:70/1/phlog/20200612-what-is-gemini)</code></p>
<p>The phlogosphere list is [2], so type <code>2</code> and enter to go back there.</p>
<p>Since we wanted to jump back a few steps in our history this time (from the 5th location, Tomasino's latest post, to the 2nd), it made sense to use the <code>history</code> command. But if you just want to go back one or two steps in your history, it's quicker to use:</p>

<p><code>VF-1&gt; back</code></p>
<p>which takes you back one step. The <code>back</code> command can, naturally, be abbreviated to just <code>b</code>, which is convenient for quickly taking several steps backward in succession. If you happen to take one step too far, you can move in the other direction with:</p>

<p><code>VF-1&gt; forward</code></p>
<p>And, yes, <code>forward</code> can be abbreviated to <code>f</code>.</p>
<p>Suppose we hadn't used <code>history</code> at all and we were still at Tomasino's most recent phlog post. If we had finished reading it and wanted to read his previous post, you might think the fastest way to proceed would be to use <code>b</code> to get back to his phlog index page and then to choose index item <code>2</code> instead of <code>1</code>. In most Gopher clients, this is indeed how you'd do this, but <code>vf1-tutorial</code> offers a much faster possibility! <code>vf1-tutorial</code> always has the most recently viewed Gopher menu stored in memory, even if you've navigated &quot;past&quot; it to .e.g. a text file, and furthermore it knows the numeric index in that menu of the text file you are currently viewing. Because of this, you can simply use:</p>

<p><code>VF-1&gt; next</code></p>
<p>or</p>

<p><code>VF-1&gt; previous</code></p>
<p>(which abbreviate to <code>n</code> and <code>prev</code> or <code>p</code> ) to move directly from one item in a Gopher menu to another without needing to revisit the menu. This is extremely convenient for stepping through consecutive entries in a phlog! Note that this will not work for those phlogs (which are in the minority but are also not exactly rare) which use item type 1 for each post, since the overall phlog menu is immediately overwritten by the menu of the first post you load.</p>
<p>Gopher selectors are defined in RFC 1436 as &quot;opaque strings&quot;, which means in principle they shouldn't be considered to have any kind of internal structure and in particular the &quot;/&quot; character has no special meaning. In practice, the overwhelming majority of selectors are mapped directly to filesystem paths and use &quot;/&quot; to separate directories. Recognising this fact, VF-1 lets you use:</p>

<p><code>VF-1&gt; up</code></p>
<p>(abbreviation <code>u</code> or <code>..</code>) to move directly &quot;up&quot; one level in the assumed directory hierarchy, from <a href="gopher://host/x/foo/bar/baz">gopher://host/x/foo/bar/baz</a> to <a href="gopher://host/1/foo/bar/">gopher://host/1/foo/bar/</a>. Instead of using <code>up</code> repeatedly, you can use the command:</p>

<p><code>VF-1&gt; root</code></p>
<p>to jump straight to the &quot;top&quot; menu of the Gopher server hosting the current item, i.e. you can jump from <a href="gopher://host/x/foo/bar/baz">gopher://host/x/foo/bar/baz</a> to <a href="gopher://host/1/">gopher://host/1/</a>. Since so much of Gopherspace is hosted at multi-user providers where each user gets their own &quot;tilde&quot; directory, <code>vf1-tutorial</code> also lets you use:</p>

<p><code>VF-1&gt; user</code></p>
<p>to jump straight from <a href="gopher://host/x/~user/foo/bar/baz">gopher://host/x/~user/foo/bar/baz</a> to <a href="gopher://host/1/~user/">gopher://host/1/~user/</a>.</p> <h2>DOING THINGS TO CONTENT</h2>
<p>We saw earlier that you can use</p>

<p><code>VF-1&gt; less</code></p>
<p>to pipe Gopher content through the <a href="/docs/linux/man/1-less/">less</a>(1) command if it doesn't fit on a single screen. Sometimes content in Gopherspace isn't too long, but rather too wide! If an author hasn't hard-wrapped their text, so that the lines are uncomfortably long and words are split across the edges of your screen, you can run:</p>

<p><code>VF-1&gt; fold</code></p>
<p>and VF-1 will wrap the lines at 70 chars by piping the content through the <a href="/docs/linux/man/1-fold/">fold</a>(1) command, assuming it is installed on your system. <code>fold</code> can be abbreviated to <code>fo</code>.</p>
<p>You can pipe Gopher content through an arbitrary shell command using the <code>shell</code> command, which can also be abbreviated to just ! For example, you could count the number of words in a phlog post with:</p>

<p><code>VF-1&gt; !wc -w</code></p>
<p>or search that post for mentions of kittens with:</p>

<p><code>VF-1&gt; !grep kitten</code></p>
<p>You can even specify a shell pipeline, e.g. you could count the number of lines mentioning kittens with:</p>

<p><code>VF-1&gt; !grep kitten | wc -l</code></p>
<p>After running a post through an external command like this, if you'd like to actually see the original content again you can just run <code>cat</code> or <code>less.</code></p>
<p>Phlog posts often have links elsewhere in Gopherspace at the end of them. When the post is a type-0 item (i.e. just a plain text file), these links are just text and most Gopher clients have no means to interact with them. If you want to follow a link, you might be tempted to pick up your mouse, highlight the URL, type <code>go</code> and then paste the URL to visit it. Put that rodent down! The mouse, that is, not the gopher. Instead, try this command:</p>

<p><code>VF-1&gt; links</code></p>
<p>VF-1 will then scan the post for URLs. Well, actually, it scans for words (i.e. things separated by spaces) which contain &quot;://&quot; and at least one &quot;.&quot;. This might not catch all URLs and it might sometimes catch things which are not URLs, but it works well enough. You will then see a menu with the results and you can use index numbers to follow any of those links without your mouse.</p>
<p>If you want to know the URL of a document you are at so that you can share it with others, just do:</p>

<p><code>VF-1&gt; url</code></p>
<p>If you want to save the document, just do:</p>

<p><code>VF-1&gt; save ~/some/random/path/somefilename.txt</code></p>
<p>If you're in a hurry, you can just do:</p>

<p><code>VF-1&gt; save</code></p>
<p>and VF-1 will try to derive a sensible filename from the current document's URL. There's no guarantee it will be pretty, or easy to remember, though.</p>
<p>If you'd like to bookmark the current document so you can return to it later, you can run:</p>

<p><code>VF-1&gt; add</code></p>
<p>Or, if you are lazy as usual, just <code>a</code>.</p>
<p>If you want to look at your bookmarks:</p>

<p><code>VF-1&gt; bookmarks</code></p>
<p>If lazy, just <code>bm</code>.</p>
<p>By default, VF-1 will name bookmarks based on the name of the Gopher menu selector that got you there, but you can provide your own name at the time of bookmarking:</p>

<p><code>VF-1&gt; add Christyotwisty's home made lemonade recipe</code></p>
<p>If you want to reorganize your bookmarks or change the names of some bookmarks, take note of the file location in the output of <code>bookmarks</code> and use a text editor to make changes.</p> <h2>ADVANCED NAVIGATION</h2>
<p>Now let's look at two tools for quick and easy navigation through gopherspace, tours and marks.</p>
<p>Sometimes you're looking at a menu and it's very long but you know you want to look at few items, one after another. Assume you're looking at <a href="phlogosphere.org">phlogosphere.org</a>, for example. How about adding the first four items to a <code>tour</code> and then going on that tour?</p> <pre>VF-1&gt; tour 1 2 3 4
VF-1&gt; tour</pre> <p>Use the tour command without any arguments to go to the next stop. This is basically your stack of items to go to. And yes, you guessed it. Use <code>t</code> if you're feeling lazy.</p>
<p>Actually, if you're really lazy, you can use ranges, too:</p> <pre>VF-1&gt; tour 1-4
VF-1&gt; tour</pre> <p>But there's more. Let's say you're looking at something pretty interesting, like the list of all the phlogs on <a href="phlogosphere.org">phlogosphere.org</a>. How about marking this place with a letter, following some links, and then returning to this location not using a bunch of <code>back</code> and <code>up</code> commands but just that one letter?</p> <pre>VF-1&gt; mark x
VF-1&gt; ... do some stuff ...
VF-1&gt; go x</pre> <p>And yes, <code>m</code> for the lazy.</p> <h2>HANDLER POWER MOVES</h2>
<p>VF-1's default handler for all text content is <a href="/docs/linux/man/1-cat/">cat</a>(1). At first blush, the idea of replacing it with <a href="/docs/linux/man/1-less/">less</a>(1) seems strange, because some content fits on one screen just fine and it would be a pain to need to quit out of an unecessary pager before being able to issue further commands to the VF-1 prompt. But <a href="/docs/linux/man/1-less/">less</a>(1) comes with a whole host of options. If you put:</p>

<p><code>handler text/* less -EFfR %s</code></p>
<p>into your VF-1 RC file (see vf1(1) for details), then less will automatically quit for content which fits on a single page ( <code>-F</code> ), and will automatically quit when you've scrolled to the bottom of longer content, too ( <code>-E</code> ), which provides quite a comfy user experience (in case you're wonering, the other arguments, <code>-fR</code>, allow for smooth handling of ANSII colour codes, widely used in Gopherspace).</p>
<p>If you use VF-1 on a remote system via <a href="/docs/linux/man/1-ssh/">ssh</a>(1), the default image handler of <a href="/docs/linux/man/1-feh/">feh</a>(1) will not be of much use. You might think that no image handler will be of much use, but <a href="/docs/linux/man/1-chafa/">chafa</a>(1) (see <a href="https://github.com/hpjansson/chafa/">https://github.com/hpjansson/chafa/</a>) can render most image formats surprisingly well in modern terminals using ANSI colour codes and Unicode block characters! Try:</p>

<p><code>image/* chafa %s</code></p> <h2>CONCLUSION</h2>
<p>You should now have a pretty good idea of how to use VF-1. Happy gophering !!</p> <h2>SEE ALSO</h2>
<p>vf1(1)</p>
