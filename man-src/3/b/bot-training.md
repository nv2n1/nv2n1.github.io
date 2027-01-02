---
title: "Bot::Training(3)"
name: "bot-training"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bot-training/"
description: "Bot::Training – Plain text training material for bots like Hailo and AI::MegaHAL"
---

<p>Bot::Training – Plain text training material for bots like Hailo and AI::MegaHAL</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bot::Training;
    use File::Slurp qw&lt; slurp &gt;;
    my $bt = Bot::Training-&gt;new;
    # Plugins I know about. Install Task::Bot::Training for more:
    my @plugins = $bt-&gt;plugins
    # Get the plugin object of a .trn file (which is just a plain text
    # file). These all work just as well:
    my $hal = $bt-&gt;file('megahal');
    my $hal = $bt-&gt;file('MegaHAL');
    my $hal = $bt-&gt;file('Bot::Training::MegaHAL');
    # Get all lines in the file with File::Slurp:
    my @test = split /\n/, slurp($hal-&gt;file);</code></pre><h2>DESCRIPTION</h2>
<p>Markov bots like Hailo and AI::MegaHAL are fun. But to get them working you either need to train them on existing training material or make your own.</p>
<p>This module provides a pluggable way to install already existing training files via the CPAN. It also comes with a command-line interface called &quot;bot-training&quot;.</p> <h2>AUTHOR</h2>
<p>Ævar Arnfjörð Bjarmason &lt;avar@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2010 Ævar Arnfjörð Bjarmason &lt;avar@cpan.org&gt;</p>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
