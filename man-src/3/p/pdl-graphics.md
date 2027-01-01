---
title: "PDL::Graphics(3)"
name: "pdl-graphics"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-graphics/"
description: "PDL::Graphics – Introduction to the PDL::Graphics modules"
---

<p>PDL::Graphics – Introduction to the PDL::Graphics modules</p> <h2>DESCRIPTION</h2>
<p>PDL has full-featured plotting abilities. Unlike MATLAB, PDL relies more on third-party libraries for its plotting features: Prima, Gnuplot, OpenGL, PLplot and PGplot. PDL has several plotting modules that you can choose from, each of them with their particular strength and weaknesses. In this page, you will find a short review of each of the main PDL::Graphics::* modules.</p> <h2>GRAPHIC MODULES REVIEWS</h2> <h3>The newest generation of PDL::Graphics modules</h3>
<p><i>PDL::Graphics::Simple</i></p>
<p>Best for: backend-independent output: you get the same plots, whichever of the graphical module you manage to install.</p>
<p>A unified backend-independent plotting interface for PDL. It implements all the functionality used in the PDL::Book examples, and it will probably be the easiest PDL::Graphics module for you to install, as it relies on any of the other ones. Because it is backend-independent, the plot you get will always be what you asked for, regardless of which plotting engine you have installed on your system.</p>
<p>Only a subset of PDL's complete graphics functionality is supported -- each individual plotting module has unique advantages and functionality that are beyond what PDL::Graphics::Simple can do.</p>
<p><i>PDL::Graphics::Gnuplot</i></p>
<p>Best for: publication-quality 2D and 3D plots</p>
<p>Gnuplot is widely used and produces publication-quality plots. It is also interactive: you can pan, scale, and rotate both 2-D and 3-D plots. And its API is powerful, simple and intuitive.</p>
<p>A video tutorial &lt;http://www.youtube.com/watch?v=hUXDQL3rZ_0&gt; is available.</p>
<p>Notice: you must install gnuplot on your computer first.</p>
<p><i>PDL::Graphics::Prima</i></p>
<p>Best for: Integration of your plots into your application GUI. Possibility to create a dedicated GUI to let your application users interact with the plotted data.</p>
<p>Lets you focus on what you want to visualize rather than the details of how you would draw it. Its killer feature is that it belongs to the the Prima GUI environment (an alternative to Tk, Gtk, Wx, etc). Prima provides an array of useful interactive widgets and a simple but powerful event-based programming model. These tools allow you to build interactive data visualization and analysis applications with sophisticated plotting and intuitive user interaction in only a few hundred lines of code. Or more simply, to include a plot into an application.</p>
<p>For this reason, PDL::Graphics::Prima's API is more complex than PDL::Graphics::Gnuplot's. It is advised to start with PDL::Graphics::Prima::Simple, which focuses on the plotting functions and does not mess with Widgets. A tutorial is available here &lt;https://metacpan.org/pod/PDL::Demos::Prima&gt;, as well as a video tutorial &lt;https://www.youtube.com/watch?v=WILd2XTz3F4&gt;.</p>
<p><i>PDL::Graphics::TriD</i></p>
<p>Best for: Plotting heavy 3D images, fast.</p>
<p>The native PDL 3D graphics library uses OpenGL as a backend for 3D plots and data visualization. With OpenGL, it is easy to manipulate the resulting 3D objects with the mouse in real time.</p>
<p>OpenGL makes PDL::Graphics::TriD a lot faster than Gnuplot to manipulate 3D images. But Gnuplot's output is publication quality, and Gnuplot is in general easier to manipulate. If you manipulate heavy images, PDL::Graphics::TriD might be the thing for you.</p> <h3>Good old PDL::Graphics modules</h3>
<p>Still well maintained, documented, and widely used.</p>
<p><i>PDL::Graphics::PLplot</i></p>
<p>Best for: Plotting 2D functions as well as 2D and 3D data sets.</p>
<p>This is an interface to the PLplot plotting library. PLplot is a modern, open source library for making scientific plots. It supports plots of both 2D and 3D data sets. PLplot is best supported for unix/linux/macosx platforms. It has an active developers community and support for win32 platforms is improving.</p>
<p><i>PDL::Graphics::PGPLOT</i></p>
<p>Best for: Plotting 2D functions. More widely used in the scientific community</p>
<p>This is an interface to the venerable PGPLOT library. PGPLOT has been widely used in the academic and scientific communities for many years. In part because of its age, PGPLOT has some limitations compared to newer packages such as PLplot (e.g. no RGB graphics). But it has many features that still make it popular in the scientific community.</p> <h2>AUTHOR</h2>
<p>Pierre Masci, 2013</p>
