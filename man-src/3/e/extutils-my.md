---
title: "ExtUtils::MY(3)"
name: "extutils-my"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-my/"
description: "ExtUtils::MY – ExtUtils::MakeMaker subclass for customization"
---

<p>ExtUtils::MY – ExtUtils::MakeMaker subclass for customization</p> <h2>SYNOPSIS</h2>
<pre><code>  # in your Makefile.PL
  sub MY::whatever {
      ...
  }</code></pre><h2>DESCRIPTION</h2>
<p><b>FOR INTERNAL USE ONLY</b></p>
<p>ExtUtils::MY is a subclass of ExtUtils::MM. It is provided in your Makefile.PL for you to add and override MakeMaker functionality.</p>
<p>It also provides a convenient alias via the MY class.</p>
<p>ExtUtils::MY might turn out to be a temporary solution, but MY won't go away.</p>
