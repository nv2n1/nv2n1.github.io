---
title: "DBIx::Class::Tree(3)"
name: "dbix-class-tree"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-tree/"
description: "DBIx::Class::Tree – Manipulate and anaylze tree structured data."
---

<p>DBIx::Class::Tree – Manipulate and anaylze tree structured data.</p> <h2>GETTING HELP/SUPPORT</h2>
<p>The community can be found via:</p>
<ul> <li>IRC: irc.perl.org#dbix-class</li> <li>Mailing list: &lt;http://lists.scsys.co.uk/mailman/listinfo/dbix-class&gt;</li> <li>RT Bug Tracker: &lt;https://rt.cpan.org/Dist/Display.html?Queue=DBIx-Class-Tree&gt;</li> <li>gitweb: &lt;http://git.shadowcat.co.uk/gitweb/gitweb.cgi?p=dbsrgits/DBIx-Class-Tree.git&gt;</li> <li>git: &lt;git://git.shadowcat.co.uk/dbsrgits/DBIx-Class-Tree.git&gt;</li>
</ul> <h2>DESCRIPTION</h2>
<p>The tree modules provide the tools to represent, modify, and analyze trees of data with DBIx::Class.</p> <h2>COMPONENTS</h2>
<p>DBIx::Class::Tree::AdjacencyList - Manage a tree of data using the common adjacency list model.</p>
<p>DBIx::Class::Tree::AdjacencyList::Ordered - Glue DBIx::Class::Ordered and DBIx::Class::Tree::AdjacencyList together.</p> <h2>DAG</h2>
<p>All tree related modules must conform to have and use the basic traversal methods of a DAG. For the most part this just means that Tree modules must provide the appearance of having multiple parents per node (via a <b>parents()</b> method) but may very well never return more than one parent. All utility modules, such as a Visitor module, should do its best to never assume that a node only has one parent. There are situations where this is not possible - in those cases the module's documentation should clearly state that it is not compatible with DAGs.</p>
<p>So far there is no Tree::DAG module, but there will be. These requirements are vague, and the requirements of Tree modules to be DAG compatible will become more defined in due course.</p> <h2>AUTHOR</h2>
<p>Aran Clary Deltac &lt;bluefeet@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
