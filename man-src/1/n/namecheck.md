---
title: "namecheck(1)"
name: "namecheck"
section: "1"
letter: "n"
url: "/docs/linux/man/1-namecheck/"
description: "namecheck – Check project names are not already taken."
---

<p>namecheck – Check project names are not already taken.</p> <h2>ABOUT</h2>
<p>This is a simple tool to automate the testing of project names at the most common Open Source / Free Software hosting environments.</p>
<p>Each new project requires a name, and those names are ideally unique. To come up with names is hard, and testing to ensure they're not already in use is time-consuming - unless you have a tool such as this one.</p> <h2>CUSTOMIZATION</h2>
<p>The script, as is, contains a list of sites, and patterns, to test against.</p>
<p>If those patterns aren't sufficient then you may create your own additions and add them to the script. If you wish to have your own version of the patterns you may save them into the file ~/.namecheckrc</p> <h2>AUTHOR</h2>
<p>Steve -- http://www.steve.org.uk/</p> <h2>LICENSE</h2>
<p>Copyright (c) 2008 by Steve Kemp. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
