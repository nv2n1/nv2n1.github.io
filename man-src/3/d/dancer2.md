---
title: "Dancer2(3)"
name: "dancer2"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2/"
description: "Dancer2 – Lightweight yet powerful web application framework"
---

<p>Dancer2 – Lightweight yet powerful web application framework</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>(If you're looking for the dancer2 command documentation via CLI, try &quot;perldoc -F $(which dancer2)&quot;.)</p>
<p>Dancer2 is the new generation of Dancer, the lightweight web framework for Perl. Dancer2 is a complete rewrite based on Moo.</p>
<p>Dancer2 can optionally use XS modules for speed, but at its core remains fatpackable (via App::FatPacker), enabling you to easily deploy Dancer2 applications on hosts that do not support custom CPAN modules.</p>
<p>Creating web applications with Dancer2 is easy and fun:</p>

<pre>    #!/usr/bin/env perl
    package HelloWorld;
    use Dancer2;
    get '/' =&gt; sub {
        return &quot;Hello, world!&quot;;
    };
    true;
    HelloWorld-&gt;to_app;
</pre>
<p>This is the main module for the Dancer2 distribution. It contains logic for creating a new Dancer2 application.</p> <h3>Documentation Index</h3>
<p>You have questions. We have answers.</p>
<ul> <li>Dancer2 Tutorial <p>Want to learn by example? The Dancer2::Manual::Tutorial will take you from installation to a working application.</p> <p>item * Quick Start</p> <p>Want to get going faster? Quick Start will help you install Dancer2 and bootstrap a new application quickly.</p> </li> <li>Dancer2 Manual <p>Want to gain understanding of Dancer2 so you can use it best? The Dancer2::Manual is a comprehensive guide to the framework.</p> </li> <li>Dancer2 Keywords <p>Looking for list of all the keywords? The DSL guide documents the entire Dancer2 DSL.</p> </li> <li>Dancer2 Config <p>Need to fine tune your application? The configuration guide is the complete reference to all configuration options.</p> </li> <li>Dancer2 Deployment <p>Ready to get your application off the ground? Deploying Dancer2 applications helps you deploy your application to a real-world host.</p> </li> <li>Dancer2 Cookbook <p>How do I...? Our cookbook comes with various recipes in many tasty flavors!</p> </li> <li>Dancer2 Plugins <p>Looking for add-on functionality for your application? The plugin guide contains our curated list of recommended plugins.</p> <p>For information on how to author a plugin, see the plugin author's guide.</p> </li> <li>Dancer2 Migration guide <p>Starting from Dancer 1? Jump over to the migration guide to learn how to make the smoothest transition to Dancer2.</p> </li>
</ul>
<p><i>Other Documentation</i></p>
<ul> <li>Core and Community Policy, and Standards of Conduct <p>The Dancer core and community policy, and standards of conduct defines what constitutes acceptable behavior in our community, what behavior is considered abusive and unacceptable, and what steps will be taken to remediate inappropriate and abusive behavior. By participating in any public forum for Dancer or its community, you are agreeing to the terms of this policy.</p> </li> <li>GitHub Wiki <p>Our GitHub wiki &lt;https://github.com/PerlDancer/Dancer2/wiki&gt; has community-contributed documentation, as well as other information that doesn't quite fit within this manual.</p> </li> <li>Contributing <p>The contribution guidelines &lt;https://github.com/PerlDancer/Dancer2/blob/master/Contributing.md&gt; describe how to set up your development environment to contribute to the development of Dancer2, Dancer2's Git workflow, submission guidelines, and various coding standards.</p> </li> <li>Deprecation Policy <p>The deprecation policy defines the process for removing old, broken, unused, or outdated code from the Dancer2 codebase. This policy is critical for guiding and shaping future development of Dancer2.</p> </li>
</ul> <h2>SECURITY REPORTS</h2>
<p>If you need to report a security vulnerability in Dancer2, send all pertinent information to dancer-security@dancer.pm &lt;mailto:dancer-security@dancer.pm&gt;, or report it via the GitHub security tool. These reports will be addressed in the earliest possible timeframe.</p> <h2>SUPPORT</h2>
<p>You are welcome to join our mailing list. For subscription information, mail address and archives see &lt;http://lists.preshweb.co.uk/mailman/listinfo/dancer-users&gt;.</p>
<p>We are also on IRC: #dancer on irc.perl.org.</p> <h2>AUTHORS</h2> <h3>CORE DEVELOPERS</h3>
<pre>    Alberto Simões
    Alexis Sukrieh
    D Ruth Holloway (GeekRuthie)
    Damien Krotkine
    David Precious
    Franck Cuny
    Jason A. Crome
    Mickey Nasriachi
    Peter Mottram (SysPete)
    Russell Jenkins
    Sawyer X
    Stefan Hornburg (Racke)
    Yanick Champoux
</pre> <h3>CORE DEVELOPERS EMERITUS</h3>
<pre>    David Golden
    Steven Humphrey
</pre> <h3>CONTRIBUTORS</h3>
<pre>    A. Sinan Unur
    Abdullah Diab
    Achyut Kumar Panda
    Ahmad M. Zawawi
    Alex Beamish
    Alexander Karelas
    Alexander Pankoff
    Alexandr Ciornii
    Andrew Beverley
    Andrew Grangaard
    Andrew Inishev
    Andrew Solomon
    Andy Jack
    Ashvini V
    B10m
    Bas Bloemsaat
    baynes
    Ben Hutton
    Ben Kaufman
    biafra
    Blabos de Blebe
    Breno G. de Oliveira
    cdmalon
    Celogeek
    Cesare Gargano
    Charlie Gonzalez
    chenchen000
    Chi Trinh
    Christian Walde
    Christopher White
    cloveistaken
    Colin Kuskie
    cym0n
    Dale Gallagher
    Dan Book (Grinnz)
    Daniel Böhmer
    Daniel Muey
    Daniel Perrett
    Dave Jacoby
    Dave Webb
    David (sbts)
    David Steinbrunner
    David Zurborg
    Davs
    Deirdre Moran
    Dennis Lichtenthäler
    Dinis Rebolo
    dtcyganov
    Elliot Holden
    Emil Perhinschi
    Erik Smit
    Fayland Lam
    ferki
    Gabor Szabo
    GeekRuthie
    geistteufel
    Gideon D'souza
    Gil Magno
    Glenn Fowler
    Graham Knop
    Gregor Herrmann
    Grzegorz Rożniecki
    Hobbestigrou
    Hunter McMillen
    ice-lenor
    icyavocado
    Ivan Bessarabov
    Ivan Kruglov
    JaHIY
    Jakob Voss
    James Aitken
    James Raspass
    James McCoy
    Jason Lewis
    Javier Rojas
    Jean Stebens
    Jens Rehsack
    Joel Berger
    Johannes Piehler
    Jonathan Cast
    Jonathan Scott Duff
    Joseph Frazer
    Julien Fiegehenn (simbabque)
    Julio Fraire
    Kaitlyn Parkhurst (SYMKAT)
    Karen Etheridge
    kbeyazli
    Keith Broughton
    lbeesley
    Lennart Hengstmengel
    Ludovic Tolhurst-Cleaver
    Mario Zieschang
    Mark A. Stratman
    Marketa Wachtlova
    Masaaki Saito
    Mateu X Hunter
    Matt Phillips
    Matt S Trout
    mauke
    Maurice
    MaxPerl
    Ma_Sys.ma
    Menno Blom
    Michael Kröll
    Michał Wojciechowski
    Mike Katasonov
    Mikko Koivunalho
    Mohammad S Anwar
    mokko
    Nick Patch
    Nick Tonkin
    Nigel Gregoire
    Nikita K
    Nuno Carvalho
    Olaf Alders
    Olivier Mengué
    Omar M. Othman
    pants
    Patrick Zimmermann
    Pau Amma
    Paul Clements
    Paul Cochrane
    Paul Williams
    Pedro Bruno
    Pedro Melo
    Philippe Bricout
    Ricardo Signes
    Rick Yakubowski
    Ruben Amortegui
    Sakshee Vijay (sakshee3)
    Sam Kington
    Samit Badle
    Sebastien Deseille (sdeseille)
    Sergiy Borodych
    Shlomi Fish
    Slava Goltser
    Snigdha
    Sorin Pop
    Steve Bertrand
    Steve Dondley
    Steven Humphrey
    Tatsuhiko Miyagawa
    Timothy Alexis Vass
    Tina Müller
    Tom Hukins
    Upasana Shukla
    Utkarsh Gupta
    Vernon Lyon
    Victor Adam
    Vince Willems
    Vincent Bachelier
    xenu
    Yves Orton
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
