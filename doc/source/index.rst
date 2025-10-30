.. myproject documentation master file, created by
   sphinx-quickstart on Thu Oct 30 14:03:56 2025.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

myproject documentation
=======================

Add your content using ``reStructuredText`` syntax. See the
`reStructuredText <https://www.sphinx-doc.org/en/master/usage/restructuredtext/index.html>`_
documentation for details.


.. toctree::
   :maxdepth: 2
   :caption: Contents:

Diagramme d'exemple
===================

Voici un exemple de flux et de diagrammes Mermaid intégrés dans la documentation Sphinx.

.. mermaid::
   :align: center
   :caption: Exemple de flux

   graph TD
       A[Données] --> B[Analyse]
       B --> C[Résultat]


.. mermaid::
   :align: center
   :caption: Exemple de flux

   flowchart TD
      A[Christmas] -->|Get money| B(Go shopping)
      B --> C{Let me think}
      C -->|One| D[Laptop]
      C -->|Two| E[iPhone]
      C -->|Three| F[fa:fa-car Car]

Voici un autre exemple plus complexe :

.. mermaid::
   :align: center
   :caption: Exemple de flux

   classDiagram
      Animal <|-- Duck
      Animal <|-- Fish
      Animal <|-- Zebra
      Animal : +int age
      Animal : +String gender
      Animal: +isMammal()
      Animal: +mate()
      class Duck{
         +String beakColor
         +swim()
         +quack()
      }
      class Fish{
         -int sizeInFeet
         -canEat()
      }
      class Zebra{
         +bool is_wild
         +run()
      }

Voici un exemple de diagramme de séquence :

.. mermaid::
   :align: center
   :caption: Exemple de flux

   sequenceDiagram
      Alice->>+John: Hello John, how are you?
      Alice->>+John: John, can you hear me?
      John-->>-Alice: Hi Alice, I can hear you!
      John-->>-Alice: I feel great!

Voici un exemple de diagramme ER :

.. mermaid::
   :align: center
   :width: 80%
   :caption: Exemple de flux

   erDiagram
      CUSTOMER ||--o{ ORDER : places
      ORDER ||--|{ ORDER_ITEM : contains
      PRODUCT ||--o{ ORDER_ITEM : includes
      CUSTOMER {
         string id
         string name
         string email
      }
      ORDER {
         string id
         date orderDate
         string status
      }
      PRODUCT {
         string id
         string name
         float price
      }
      ORDER_ITEM {
         int quantity
         float price
      }

Et voici un exemple de diagramme C4 Context :

.. mermaid::
   :caption: Exemple de flux

   C4Context
      title System Context diagram for Internet Banking System
      Enterprise_Boundary(b0, "BankBoundary0") {
         Person(customerA, "Banking Customer A", "A customer of the bank, with personal bank accounts.")
         Person(customerB, "Banking Customer B")
         Person_Ext(customerC, "Banking Customer C", "desc")

         Person(customerD, "Banking Customer D", "A customer of the bank, <br/> with personal bank accounts.")

         System(SystemAA, "Internet Banking System", "Allows customers to view information about their bank accounts, and make payments.")

         Enterprise_Boundary(b1, "BankBoundary") {
               SystemDb_Ext(SystemE, "Mainframe Banking System", "Stores all of the core banking information about customers, accounts, transactions, etc.")

               System_Boundary(b2, "BankBoundary2") {
                  System(SystemA, "Banking System A")
                  System(SystemB, "Banking System B", "A system of the bank, with personal bank accounts. next line.")
               }

               System_Ext(SystemC, "E-mail system", "The internal Microsoft Exchange e-mail system.")
               SystemDb(SystemD, "Banking System D Database", "A system of the bank, with personal bank accounts.")

               Boundary(b3, "BankBoundary3", "boundary") {
                  SystemQueue(SystemF, "Banking System F Queue", "A system of the bank.")
                  SystemQueue_Ext(SystemG, "Banking System G Queue", "A system of the bank, with personal bank accounts.")
               }
         }
      }

      BiRel(customerA, SystemAA, "Uses")
      BiRel(SystemAA, SystemE, "Uses")
      Rel(SystemAA, SystemC, "Sends e-mails", "SMTP")
      Rel(SystemC, customerA, "Sends e-mails to")