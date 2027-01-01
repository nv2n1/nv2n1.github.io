---
title: "Mojolicious::Guides::Contributing(3)"
name: "mojolicious-guides-contributing"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-guides-contributing/"
description: "Mojolicious::Guides::Contributing – Contributing to Mojolicious"
---

<p>Mojolicious::Guides::Contributing – Contributing to Mojolicious</p> <h2>OVERVIEW</h2>
<p>There are many ways to contribute to Mojolicious, this guide will show you a few of them.</p> <h2>PERL FOUNDATION BOYCOTT</h2>
<p>Due to a lack of transparency and accountability of and by the board, we are <b>boycotting</b> The Perl Foundation. Recent events regarding the Community Affairs Team have unfortunately shown that it does not represent values such as <b>openness</b> and <b>inclusion</b> to the same extent we do anymore. The Mojolicious Project and its core team will therefore be withdrawing from Foundation involvement and Foundation-run activities, and we ask you to cease personal donations to the Foundation until it has been reformed.</p>
<p>Members of the Mojolicious community are encouraged to politely, but firmly, advocate for the same values in a way that they see fit, while not violating the Mojolicious Code of Conduct.</p> <h2>REPORTING BUGS</h2>
<p>We use the GitHub issue tracker &lt;https://github.com/mojolicious/mojo/issues&gt;, so you'll need to create a (free) GitHub account to be able to submit issues, comments and pull requests.</p>
<p>First of all, make sure you are using the latest version of Mojolicious, it is quite likely that your bug has already been fixed. If that doesn't help, take a look at the list of currently open issues, perhaps it has already been reported by someone else and you can just add a comment confirming it.</p>
<p>If it hasn't been reported yet, try to prepare a test case demonstrating the bug, you are not expected to fix it yourself, but you'll have to make sure the developers can replicate your problem. Sending in your whole application generally does more harm than good, the &quot;t&quot; directory of this distribution has many good examples for how to do it right. Writing a test is usually the hardest part of fixing a bug, so the better your test case the faster it can be fixed. ;)</p>
<p>And don't forget to add a descriptive title and text, when you create a new issue. If your issue does not contain enough information or is unintelligible, it might get closed pretty quickly. But don't be disheartened, if there's new activity it will get reopened just as quickly.</p> <h3>Reporting security issues</h3>
<p>Please report security issues directly to Sebastian Riedel (&quot;kraih@mojolicious.org&quot;), and give us a few days to develop and release a proper fix.</p> <h2>RESOLVING ISSUES</h2>
<p>There are many ways in which you can help us resolve existing issues on the GitHub issue tracker &lt;https://github.com/mojolicious/mojo/issues&gt;.</p>
<p>Can you replicate the problem on your computer? Add a comment saying that you're seeing the same. Perhaps you can provide additional information that will make it easier for others to replicate the problem, maybe even contribute a better test case.</p>
<p>And for all code contributions we very much appreciate additional testing and code review, just add a comment to show your approval or to point out flaws that need to be addressed.</p> <h2>CONTRIBUTING DOCUMENTATION</h2>
<p>One of the easiest ways to contribute to Mojolicious is through documentation improvements. While the Mojolicious::Guides are carefully curated by the core team, everybody with a (free) GitHub account can make changes and add new information to the Mojolicious wiki &lt;https://github.com/mojolicious/mojo/wiki&gt;.</p>
<p>Pull requests with additions or changes to the documentation included in the Mojolicious distribution follow the same rules as code contributions. Please don't send pull requests for overly simplistic changes, such as the addition of a comma or semicolon.</p> <h2>CONTRIBUTING CODE</h2>
<p>All code contributions should be sent as GitHub pull requests &lt;https://help.github.com/articles/using-pull-requests&gt;. But please try to avoid pull requests with very simplistic changes, such as a single typo fix somewhere in the documentation or comments.</p>
<p>An expressive title and detailed description are invaluable during the review process, which usually ends when members of the community have voiced their opinions and the core team reviewed the changes. For a pull request to get merged it requires three positive reviews from voting members of the core team.</p>
<p>All code changes should emulate the style of the surrounding code, include tests that fail without them, and update relevant documentation.</p>
<p>AI-assisted contributions are welcome, but we expect all contributions to be submitted by a human who takes full responsibility for them.</p>
<p>While the Mojolicious distribution covers a wide range of features, we are rather conservative when it comes to adding new ones. So if your contribution is not a simple bug fix, it is <b>strongly recommended</b> that you discuss it in advance in the Forum &lt;https://forum.mojolicious.org&gt; or the official IRC channel &quot;#mojo&quot; on &quot;irc.libera.chat&quot; (chat now! &lt;https://web.libera.chat/#mojo&gt;), to avoid unnecessary work and to increase its chances of getting accepted.</p>
<p>The following mission statement and rules are the foundation of all Mojo and Mojolicious development. Please make sure that your contribution aligns well with them before sending a pull request.</p> <h3>Mission statement</h3>
<p>Mojo is a web development toolkit, with all the basic tools and helpers needed to write simple web applications and higher level web frameworks, such as Mojolicious.</p>
<p>All components should be reusable in other projects, and in a UNIXish way only loosely coupled.</p>
<p>Especially for people new to Perl it should be as easy as possible to install Mojolicious and get started. Writing web applications can be one of the most fun ways to learn a language!</p>
<p>For developers of other web frameworks, it should be possible to reuse all the infrastructure and just consider the higher levels of the Mojolicious distribution an example application.</p> <h3>Rules</h3>
<p>General rules for the project:</p>

<p>Web development should be easy and fun, this is what we optimize for.</p><p>The web is a moving target, to stay relevant we have to stay in motion too.</p>
<p>Keep it simple, no magic unless absolutely necessary.</p>
<p>The installation process should be as fast and painless as possible. (Less than a minute on most common hardware is a good rule of thumb)</p>
<p>It's not a feature without a test and documentation.</p>
<p>A feature is only needed when the majority of the user base benefits from it.</p>
<p>Features may only be changed in a major release, to fix a serious security issue, or after being deprecated for at least 3 months.</p>
<p>Refactoring and deprecations should be avoided if there are no substantial benefits.</p>
<p>New features can be marked as experimental to be excluded from deprecation policies.</p>
<p>A major release is signaled by a new major version number and a unique code name based on a Unicode character.</p>
<p>Only add dependencies if absolutely necessary and make them optional if possible.</p>
<p>Emulate the style of the existing code and documentation, but don't be afraid to adopt newer best practices if you can apply them consistently.</p>
<p>Domain specific languages should be avoided in favor of Perl-ish solutions.</p>
<p>Documentation belongs to the guides, module POD is just an API reference.</p>
<p>The main focus of the included documentation should be on examples, no walls of text. (An example for every one or two sentences is a good rule of thumb)</p>
<p>Everything should be ordered alphabetically if possible, or at least be consistent if not.</p>
<p>The main source code repository should always be kept in a stable state, use feature branches for actual development.</p>
<p>Code has to be run through Perl::Tidy with the included .perltidyrc &lt;https://github.com/mojolicious/mojo/blob/main/.perltidyrc&gt;, and everything should look like it was written by a single person.</p>
<p>Functions and methods should be as short as possible, no spaghetti code.</p>
<p>Comments should be correctly capitalized, and funny if possible, punctuation is optional if it doesn't increase readability.</p>
<p>No names outside of &quot;Mojolicious.pm&quot;.</p> <h3>Voting Rules</h3>
<p>The voting process used to make decisions for the project:</p>

<p>A feature can be added or modified when at least 3 members of the core team have cast a vote in favour, or the BDFL overruled the vote.</p><p>Any core team member may nominate new members, who must then be accepted by a 2/3 majority vote.</p>
<p>Sebastian has veto rights on all decisions and will resolve issues that could not be decided with a vote.</p> <h2>CODE OF CONDUCT</h2>
<p>Like the technical community as a whole, the Mojolicious team and community is made up of a mixture of professionals and volunteers from all over the world, working on every aspect of the mission - including mentorship, teaching, and connecting people.</p>
<p>Diversity is one of our huge strengths, but it can also lead to communication issues and unhappiness. To that end, we have a few ground rules that we ask people to adhere to. This code applies equally to founders, mentors and those seeking help and guidance.</p>
<p>This isn't an exhaustive list of things that you can't do. Rather, take it in the spirit in which it’s intended - a guide to make it easier to enrich all of us and the technical communities in which we participate.</p>
<p>This code of conduct applies to all spaces managed by the Mojolicious project. This includes IRC, the mailing lists, the issue tracker, and any other forums created by the project team which the community uses for communication. In addition, violations of this code outside these spaces may affect a person's ability to participate within them.</p>
<p>If you believe someone is violating the code of conduct, we ask that you report it by emailing Joel Berger (&quot;jberger@mojolicious.org&quot;) or other members of the team.</p>
<ul> <li><b>Be friendly and patient.</b></li> <li><b>Be welcoming.</b> We strive to be a community that welcomes and supports people of all backgrounds and identities. This includes, but is not limited to members of any race, ethnicity, culture, national origin, colour, immigration status, social and economic class, educational level, sex, sexual orientation, gender identity and expression, age, size, family status, political belief, religion, and mental and physical ability.</li> <li><b>Be considerate.</b> Your work will be used by other people, and you in turn will depend on the work of others. Any decision you take will affect users and colleagues, and you should take those consequences into account when making decisions. Remember that we're a world-wide community, so you might not be communicating in someone else's primary language.</li> <li><b>Be respectful.</b> Not all of us will agree all the time, but disagreement is no excuse for poor behavior and poor manners. We might all experience some frustration now and then, but we cannot allow that frustration to turn into a personal attack. It’s important to remember that a community where people feel uncomfortable or threatened is not a productive one. Members of the Mojolicious community should be respectful when dealing with other members as well as with people outside the Mojolicious community.</li> <li><b>Be careful in the words that you choose.</b> We are a community of professionals, and we conduct ourselves professionally. Be kind to others. Do not insult or put down other participants. Harassment and other exclusionary behavior aren't acceptable. This includes, but is not limited to:</li>
</ul> <ul> <li>Violent threats or language directed against another person.</li> <li>Discriminatory jokes and language.</li> <li>Posting sexually explicit or violent material.</li> <li>Posting (or threatening to post) other people's personally identifying information (&quot;doxing&quot;).</li> <li>Personal insults, especially those using racist or sexist terms.</li> <li>Unwelcome sexual attention.</li> <li>Advocating for, or encouraging, any of the above behavior.</li> <li>Repeated harassment of others. In general, if someone asks you to stop, then stop.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd><b>When we disagree, try to understand why.</b> Disagreements, both social and technical, happen all the time and Mojolicious is no exception. It is important that we resolve disagreements and differing views constructively. Remember that we’re different. The strength of Mojolicious comes from its varied community, people from a wide range of backgrounds. Different people have different perspectives on issues. Being unable to understand why someone holds a viewpoint doesn’t mean that they’re wrong. Don’t forget that it is human to err and blaming each other doesn’t get us anywhere. Instead, focus on helping to resolve issues and learning from mistakes.</dd>
</dl> <h2>FORK POLICY</h2>
<p>The Mojolicious core team believes that there is a lot of value in the entire toolkit being a unified project. Forks drain resources from a project, not just mindshare but also very valuable bug reports and patches, which can have very serious security implications. Therefore we ask that you please not publically fork pieces of the Mojolicious distribution without our consent. As doing so is against our express wishes, individuals who engage in unauthorized forking may be denied from participating in community sponsored spaces.</p>
<p>For developers considering the use of a forked module, we strongly recommend that you make yourself familiar with its history and track record. While many parts of Mojolicious have been forked in the past, very few forks have been able to keep up with Mojolicious development, and most are missing critical bug fixes.</p> <h2>MORE</h2>
<p>You can continue with Mojolicious::Guides now or take a look at the Mojolicious wiki &lt;https://github.com/mojolicious/mojo/wiki&gt;, which contains a lot more documentation and examples by many different authors.</p> <h2>SUPPORT</h2>
<p>If you have any questions the documentation might not yet answer, don't hesitate to ask in the Forum &lt;https://forum.mojolicious.org&gt;, or on IRC &lt;https://web.libera.chat/#mojo&gt;.</p>
