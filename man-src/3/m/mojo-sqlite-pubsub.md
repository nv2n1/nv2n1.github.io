---
title: "Mojo::SQLite::PubSub(3)"
name: "mojo-sqlite-pubsub"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-sqlite-pubsub/"
description: "Mojo::SQLite::PubSub – (DEPRECATED) Publish/Subscribe"
---

<p>Mojo::SQLite::PubSub – (DEPRECATED) Publish/Subscribe</p> <h2>DESCRIPTION</h2>
<p>Mojo::SQLite::PubSub is DEPRECATED and now an empty package. It was originally written as a toy following the API of Mojo::Pg::PubSub, but as SQLite is serverless and has no ability to notify clients, it is not possible to implement an efficient pubsub system as in for example PostgreSQL, Redis, or websockets. Consider instead using the pubsub facilities of Mojo::Pg, Mojo::Redis2, or Mercury.</p> <h2>SEE ALSO</h2>
<p>Mojo::Pg::PubSub, Mojo::Redis2, mercury</p>
