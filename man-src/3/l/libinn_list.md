---
title: "libinn_list(3)"
name: "libinn_list"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libinn_list/"
description: "list – list routines"
---

<p>list – list routines</p> <h2>SYNOPSIS</h2>
<pre><code>    #include &lt;inn/list.h&gt;
    struct node {
        struct node *succ;
        struct node *pred;
    };
    struct list {
        struct node *head;
        struct node *tail;
        struct node *tailpred;
    };
    void list_new(struct list *list);
    struct node *list_addhead(struct list *list, struct node *node);
    struct node *list_addtail(struct list *list, struct node *node);
    struct node *list_head(struct list *list);
    struct node *list_tail(struct list *list);
    struct node *list_succ(struct node *node);
    struct node *list_pred(struct node *node);
    struct node *list_remhead(struct list *list);
    struct node *list_remtail(struct list *list);
    struct node *list_remove(struct node *node);
    struct node *list_insert(struct list *list, struct node *node,
                             struct node *pred);
    bool list_isempty(struct list *list);</code></pre><h2>DESCRIPTION</h2>
<p><b>list_new</b> initialises the list header <i>list</i> so as to create an empty list.</p>
<p><b>list_addhead</b> adds <i>node</i> to the head of <i>list</i>, returning the node just added.</p>
<p><b>list_addtail</b> adds <i>node</i> to the tail of <i>list</i>, returning the node just added.</p>
<p><b>list_head</b> returns a pointer to the node at the head of <i>list</i> or <b>NULL</b> if the list is empty.</p>
<p><b>list_tail</b> returns a pointer to the node at the tail of <i>list</i> or <b>NULL</b> if the list is empty.</p>
<p><b>list_succ</b> returns the next (successor) node on the list after <i>node</i> or <b>NULL</b> if <i>node</i> was the final node.</p>
<p><b>list_pred</b> returns the previous (predecessor) node on the list before <i>node</i> or <b>NULL</b> if <i>node</i> was the first node.</p>
<p><b>list_remhead</b> removes the first node from <i>list</i> and returns it to the caller. If the list is empty <b>NULL</b> is returned.</p>
<p><b>list_remtail</b> removes the last node from <i>list</i> and returns it to the caller. If the list is empty <b>NULL</b> is returned.</p>
<p><b>list_remove</b> removes <i>node</i> from the list it is on and returns it to the caller.</p>
<p><b>list_insert</b> inserts <i>node</i> onto <i>list</i> after the node <i>pred</i>. If <i>pred</i> is <b>NULL</b> then <i>node</i> is added to the head of <i>list</i>.</p> <h2>HISTORY</h2>
<p>Written by Alex Kiernan &lt;alex.kiernan@thus.net&gt; for InterNetNews 2.4.0.</p>
