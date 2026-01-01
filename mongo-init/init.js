db = db.getSiblingDB('mongotask');

db.tasks.insertMany([
  { "title": "course" },
  { "title": "training" },
  { "title": "pause" }
]);

print('Initialized mongotask database with sample data.');
